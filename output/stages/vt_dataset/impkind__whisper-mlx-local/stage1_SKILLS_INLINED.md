---
name: whisper-mlx-local
description: "Free local speech-to-text for Telegram and WhatsApp using MLX Whisper on Apple Silicon. Private, no API costs."
metadata:
  openclaw:
    emoji: "🎤"
    version: "1.5.0"
    author: "Community"
    repo: "https://github.com/ImpKind/local-whisper"
    requires:
      os: ["darwin"]
      arch: ["arm64"]
      bins: ["python3"]
    install:
      - id: "deps"
        kind: "manual"
        label: "Install dependencies"
        instructions: "pip3 install -r requirements.txt"
---

# Local Whisper

**Transcribe voice messages for free on Telegram and WhatsApp.** No API keys. No costs. Runs on your Mac.

## The Problem

Voice transcription APIs cost money:
- OpenAI Whisper: **$0.006/minute**
- Groq: **$0.001/minute**  
- AssemblyAI: **$0.01/minute**

If you transcribe a lot of Telegram voice messages, it adds up.

## The Solution

This skill runs Whisper **locally on your Mac**. Same quality, **zero cost**.

- ✅ Free forever
- ✅ Private (audio never leaves your Mac)
- ✅ Fast (~1 second per message)
- ✅ Works offline

## ⚠️ Important Notes

- **First run downloads ~1.5GB model** — be patient, this only happens once
- **First transcription is slow** — model loads into memory (~10-30 seconds), then it's instant
- **Already using OpenAI API for transcription?** Replace your existing `tools.media.audio` config with the one below

## Quick Start

### 1. Install dependencies
```bash
pip3 install -r requirements.txt
```

### 2. Start the daemon
```bash
python3 scripts/daemon.py
```
First run will download the Whisper model (~1.5GB). Wait for "Ready" message.

### 3. Add to OpenClaw config

Add this to your `~/.openclaw/openclaw.json`:

```json
{
  "tools": {
    "media": {
      "audio": {
        "enabled": true,
        "models": [
          {
            "type": "cli",
            "command": "~/.openclaw/workspace/skills/local-whisper/scripts/transcribe.sh",
            "args": ["{{MediaPath}}"],
            "timeoutSeconds": 60
          }
        ]
      }
    }
  }
}
```

### 4. Restart gateway
```bash
openclaw gateway restart
```

Now voice messages from Telegram, WhatsApp, etc. will be transcribed locally for free!

### Manual test
```bash
./scripts/transcribe.sh voice_message.ogg
```

## Use Case: Telegram Voice Messages

Instead of paying for OpenAI API to transcribe incoming voice messages, point OpenClaw to this local daemon. Free transcription forever.

## Auto-Start on Login

```bash
cp com.local-whisper.plist ~/Library/LaunchAgents/
launchctl load ~/Library/LaunchAgents/com.local-whisper.plist
```

## API

Daemon runs at `localhost:8787`:

```bash
curl -X POST http://localhost:8787/transcribe -F "file=@audio.ogg"
# {"text": "Hello world", "language": "en"}
```

## Translation

Any language → English:

```bash
./scripts/transcribe.sh spanish_audio.ogg --translate
```

## Requirements

- macOS with Apple Silicon (M1/M2/M3/M4)
- Python 3.9+

## License

MIT

## [Additional Markdown]

### README.md

# 🎤 Local Whisper

[![ClawdHub](https://img.shields.io/badge/ClawdHub-whisper--mlx--local-orange)](https://clawdhub.com/skills/whisper-mlx-local)
[![GitHub](https://img.shields.io/badge/GitHub-ImpKind%2Flocal--whisper-blue?logo=github)](https://github.com/ImpKind/local-whisper)

**Transcribe voice messages for free.** Runs locally on your Mac.

## Why?

Voice transcription APIs charge per minute. This skill does the same thing **for free** — runs Whisper directly on your Mac's Apple Silicon.

- ✅ **Free** — no API costs, ever
- ✅ **Private** — audio stays on your machine
- ✅ **Fast** — ~1 second per voice message
- ✅ **Offline** — works without internet

## Install

```bash
git clone https://github.com/ImpKind/local-whisper
cd local-whisper
pip3 install -r requirements.txt
```

## Use

```bash
# Start daemon (keeps model loaded)
python3 scripts/daemon.py

# Transcribe
./scripts/transcribe.sh voice_message.ogg
```

## Auto-Start

```bash
cp com.local-whisper.plist ~/Library/LaunchAgents/
launchctl load ~/Library/LaunchAgents/com.local-whisper.plist
```

## Requirements

- macOS with Apple Silicon (M1/M2/M3/M4)
- Python 3.9+

## License

MIT


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "impkind",
  "slug": "whisper-mlx-local",
  "displayName": "Local Whisper",
  "latest": {
    "version": "1.5.0",
    "publishedAt": 1769908058400,
    "commit": "https://github.com/clawdbot/skills/commit/3e393a0151295c49aef1099bea0b7f5d9387f7e0"
  },
  "history": [
    {
      "version": "1.2.0",
      "publishedAt": 1769898919721,
      "commit": "https://github.com/clawdbot/skills/commit/a7a36fcd553854e3c03e360343ae7b47c794705b"
    }
  ]
}
```

### requirements.txt

```text
# local-whisper - Speech-to-text for OpenClaw
# Local Whisper - Speech to text

# Core
python-dotenv>=1.0.0

# OpenAI Whisper API
openai>=1.12.0

# Groq API (optional - fast & cheap cloud)
groq>=0.4.0

# Local faster-whisper (optional - CPU-based)
faster-whisper>=1.0.0

# MLX Lightning Whisper (Apple Silicon - fastest local option)
# Only works on macOS with M1/M2/M3/M4
lightning-whisper-mlx>=0.0.10; sys_platform == "darwin" and platform_machine == "arm64"
```

### scripts/daemon.py

```python
#!/usr/bin/env python3
"""
Clawdbot Whisper Daemon

HTTP server for fast speech-to-text transcription.
Pre-loads the model for sub-second response times.

Usage:
    python daemon.py [--port 8787] [--backend mlx] [--model distil-large-v3]

Endpoints:
    POST /transcribe   - Transcribe audio file
    GET  /health       - Health check
    GET  /status       - Transcriber info and stats
"""

import argparse
import json
import logging
import os
import sys
import tempfile
import time
from http.server import HTTPServer, BaseHTTPRequestHandler
from urllib.parse import parse_qs, urlparse

# Add scripts directory to path for imports
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from transcriber import Transcriber, TranscriptionError

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s [%(levelname)s] %(message)s',
    datefmt='%Y-%m-%d %H:%M:%S'
)
logger = logging.getLogger(__name__)

# Global state
transcriber: Transcriber = None
stats = {
    "requests": 0,
    "successful": 0,
    "failed": 0,
    "total_audio_bytes": 0,
    "total_transcription_ms": 0,
    "started_at": None,
}


class WhisperHandler(BaseHTTPRequestHandler):
    """HTTP request handler for whisper daemon."""

    def log_message(self, format, *args):
        """Override to use our logger."""
        logger.info(f"{self.address_string()} - {format % args}")

    def send_json(self, data: dict, status: int = 200):
        """Send JSON response."""
        body = json.dumps(data).encode('utf-8')
        self.send_response(status)
        self.send_header('Content-Type', 'application/json')
        self.send_header('Content-Length', len(body))
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        """Handle GET requests."""
        parsed = urlparse(self.path)
        path = parsed.path

        if path == '/health':
            self.send_json({"status": "ok"})
        
        elif path == '/status':
            info = transcriber.get_info() if transcriber else {}
            self.send_json({
                "status": "ok",
                "transcriber": info,
                "stats": stats,
            })
        
        else:
            self.send_json({"error": "Not found"}, 404)

    def do_POST(self):
        """Handle POST requests."""
        parsed = urlparse(self.path)
        path = parsed.path

        if path == '/transcribe':
            self.handle_transcribe()
        else:
            self.send_json({"error": "Not found"}, 404)

    def handle_transcribe(self):
        """Handle transcription request."""
        global stats
        stats["requests"] += 1

        try:
            # Get content length
            content_length = int(self.headers.get('Content-Length', 0))
            if content_length == 0:
                self.send_json({"error": "No audio data"}, 400)
                stats["failed"] += 1
                return

            # Check content type
            content_type = self.headers.get('Content-Type', '')
            
            # Handle multipart form data
            if 'multipart/form-data' in content_type:
                self.send_json({"error": "Use application/octet-stream or send file path as JSON"}, 400)
                stats["failed"] += 1
                return
            
            # Handle JSON with file path
            if 'application/json' in content_type:
                body = self.rfile.read(content_length)
                data = json.loads(body)
                audio_path = data.get('file') or data.get('path')
                language = data.get('language')
                translate = data.get('translate', False)
                
                if not audio_path:
                    self.send_json({"error": "Missing 'file' or 'path' in JSON"}, 400)
                    stats["failed"] += 1
                    return
                
                if not os.path.exists(audio_path):
                    self.send_json({"error": f"File not found: {audio_path}"}, 400)
                    stats["failed"] += 1
                    return
                
                stats["total_audio_bytes"] += os.path.getsize(audio_path)
                
            # Handle raw audio data
            else:
                audio_data = self.rfile.read(content_length)
                stats["total_audio_bytes"] += len(audio_data)
                
                # Parse query params for options
                query = parse_qs(urlparse(self.path).query)
                language = query.get('language', [None])[0]
                translate = query.get('translate', ['false'])[0].lower() == 'true'
                
                # Write to temp file
                ext = '.wav'  # Default, could detect from content-type
                if 'audio/ogg' in content_type or 'audio/opus' in content_type:
                    ext = '.ogg'
                elif 'audio/mpeg' in content_type or 'audio/mp3' in content_type:
                    ext = '.mp3'
                elif 'audio/m4a' in content_type:
                    ext = '.m4a'
                
                with tempfile.NamedTemporaryFile(suffix=ext, delete=False) as f:
                    f.write(audio_data)
                    audio_path = f.name

            # Transcribe
            start_time = time.time()
            
            # Handle per-request translation mode
            if translate and not transcriber.translation_mode:
                # Create a temporary transcriber with translation mode
                try:
                    temp_transcriber = Transcriber(
                        backend=transcriber.backend,
                        model=transcriber.model,
                        translation_mode=True,
                    )
                    text = temp_transcriber.transcribe(audio_path, language=language)
                except Exception as e:
                    logger.warning(f"Translation mode failed, falling back to transcription: {e}")
                    text = transcriber.transcribe(audio_path, language=language)
            else:
                text = transcriber.transcribe(audio_path, language=language)
            
            duration_ms = int((time.time() - start_time) * 1000)
            stats["successful"] += 1
            stats["total_transcription_ms"] += duration_ms

            # Clean up temp file if we created one
            if 'audio_data' in locals():
                try:
                    os.unlink(audio_path)
                except:
                    pass

            self.send_json({
                "text": text,
                "duration_ms": duration_ms,
                "backend": transcriber.backend,
            })

        except TranscriptionError as e:
            logger.error(f"Transcription error: {e}")
            stats["failed"] += 1
            self.send_json({"error": str(e)}, 500)
        
        except Exception as e:
            logger.error(f"Unexpected error: {e}")
            stats["failed"] += 1
            self.send_json({"error": f"Internal error: {e}"}, 500)


def warmup_transcriber():
    """Warm up the transcriber with a silent audio file to prime all caches."""
    import wave
    import struct
    
    logger.info("Warming up transcriber...")
    warmup_file = tempfile.NamedTemporaryFile(suffix='.wav', delete=False)
    try:
        # Create 1 second of silence (16kHz mono)
        with wave.open(warmup_file.name, 'w') as wav:
            wav.setnchannels(1)
            wav.setsampwidth(2)
            wav.setframerate(16000)
            # 1 second of silence
            wav.writeframes(struct.pack('<' + 'h' * 16000, *([0] * 16000)))
        
        # Transcribe it (result will be empty, but model is now warm)
        start = time.time()
        transcriber.transcribe(warmup_file.name)
        elapsed = int((time.time() - start) * 1000)
        logger.info(f"Warmup complete in {elapsed}ms")
    except Exception as e:
        logger.warning(f"Warmup failed (non-fatal): {e}")
    finally:
        try:
            os.unlink(warmup_file.name)
        except:
            pass


def main():
    global transcriber, stats

    parser = argparse.ArgumentParser(description='Clawdbot Whisper Daemon')
    parser.add_argument('--port', type=int, default=int(os.getenv('CLAWD_WHISPER_PORT', '8787')))
    parser.add_argument('--backend', default=os.getenv('CLAWD_WHISPER_BACKEND', 'auto'))
    parser.add_argument('--model', default=os.getenv('CLAWD_WHISPER_MODEL', 'distil-large-v3'))
    parser.add_argument('--translate', action='store_true', help='Translation mode (to English)')
    parser.add_argument('--no-warmup', action='store_true', help='Skip warmup transcription')
    args = parser.parse_args()

    # Initialize transcriber
    logger.info(f"Initializing transcriber: backend={args.backend}, model={args.model}")
    try:
        transcriber = Transcriber(
            backend=args.backend,
            model=args.model,
            translation_mode=args.translate,
        )
    except Exception as e:
        logger.error(f"Failed to initialize transcriber: {e}")
        sys.exit(1)

    # Warm up the model
    if not args.no_warmup:
        warmup_transcriber()

    # Start server
    stats["started_at"] = time.strftime('%Y-%m-%d %H:%M:%S')
    server = HTTPServer(('127.0.0.1', args.port), WhisperHandler)
    
    logger.info(f"Whisper daemon listening on http://127.0.0.1:{args.port}")
    logger.info(f"Backend: {transcriber.backend}, Model: {transcriber.model}")
    logger.info("Endpoints: POST /transcribe, GET /health, GET /status")
    
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        logger.info("Shutting down...")
        server.shutdown()


if __name__ == '__main__':
    main()
```

### scripts/transcribe.sh

```shell
#!/bin/bash
#
# local-whisper CLI
# Fast speech-to-text transcription for Clawdbot
#
# Usage:
#   transcribe.sh <audio_file> [--translate] [--language XX]
#
# Tries daemon first (fast), falls back to direct Python if unavailable.

set -e

DAEMON_URL="${CLAWD_WHISPER_URL:-http://localhost:8787}"
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

# Parse arguments
AUDIO_FILE=""
TRANSLATE="false"
LANGUAGE=""

while [[ $# -gt 0 ]]; do
    case $1 in
        --translate|-t)
            TRANSLATE="true"
            shift
            ;;
        --language|-l)
            LANGUAGE="$2"
            shift 2
            ;;
        --help|-h)
            echo "Usage: transcribe.sh <audio_file> [--translate] [--language XX]"
            echo ""
            echo "Options:"
            echo "  --translate, -t    Translate to English"
            echo "  --language, -l XX  Source language (ISO-639-1 code)"
            echo "  --help, -h         Show this help"
            exit 0
            ;;
        *)
            if [[ -z "$AUDIO_FILE" ]]; then
                AUDIO_FILE="$1"
            else
                echo "Error: Unexpected argument: $1" >&2
                exit 1
            fi
            shift
            ;;
    esac
done

if [[ -z "$AUDIO_FILE" ]]; then
    echo "Error: No audio file specified" >&2
    echo "Usage: transcribe.sh <audio_file> [--translate] [--language XX]" >&2
    exit 1
fi

if [[ ! -f "$AUDIO_FILE" ]]; then
    echo "Error: File not found: $AUDIO_FILE" >&2
    exit 1
fi

# Convert to absolute path
AUDIO_FILE="$(cd "$(dirname "$AUDIO_FILE")" && pwd)/$(basename "$AUDIO_FILE")"

# Try daemon first (fast path)
try_daemon() {
    local json_payload
    json_payload=$(cat <<EOF
{"file": "$AUDIO_FILE", "translate": $TRANSLATE${LANGUAGE:+, "language": "$LANGUAGE"}}
EOF
)
    
    local response
    response=$(curl -s -X POST "$DAEMON_URL/transcribe" \
        -H "Content-Type: application/json" \
        -d "$json_payload" \
        --connect-timeout 2 \
        --max-time 120 2>/dev/null) || return 1
    
    # Check for error
    if echo "$response" | grep -q '"error"'; then
        local error
        error=$(echo "$response" | python3 -c "import sys,json; print(json.load(sys.stdin).get('error','Unknown error'))" 2>/dev/null)
        echo "Daemon error: $error" >&2
        return 1
    fi
    
    # Extract text
    echo "$response" | python3 -c "import sys,json; print(json.load(sys.stdin).get('text',''))" 2>/dev/null
    return 0
}

# Fallback to mlx_whisper CLI with local models
try_direct() {
    export PATH="$PATH:$HOME/Library/Python/3.9/bin"
    local MODEL_PATH="$SCRIPT_DIR/mlx_models/medium"
    
    # Check for local model
    if [[ ! -d "$MODEL_PATH" ]]; then
        MODEL_PATH="$SCRIPT_DIR/mlx_models/medium"
    fi
    
    if [[ ! -d "$MODEL_PATH" ]]; then
        echo "Error: No local MLX model found in $SCRIPT_DIR/mlx_models/" >&2
        return 1
    fi
    
    local args=("$AUDIO_FILE" "--model" "$MODEL_PATH" "--output-format" "txt")
    
    if [[ "$TRANSLATE" == "true" ]]; then
        args+=("--task" "translate")
    fi
    
    if [[ -n "$LANGUAGE" ]]; then
        args+=("--language" "$LANGUAGE")
    fi
    
    # Run mlx_whisper and extract just the text
    local output
    output=$(mlx_whisper "${args[@]}" 2>&1)
    
    # Extract transcription lines (format: [00:00.000 --> 00:00.000] text)
    echo "$output" | sed -n 's/^\[.*\] //p' | tr '\n' ' ' | sed 's/  */ /g;s/^ *//;s/ *$//'
}

# Main
if try_daemon; then
    exit 0
fi

echo "Daemon unavailable, trying direct transcription..." >&2
try_direct
```

### scripts/transcribe_large.sh

```shell
#!/bin/bash
#
# transcribe_large.sh - Use distil-large-v3 for long audio files
#
# Usage:
#   transcribe_large.sh <audio_file> [--translate]

set -e

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
AUDIO_FILE="$1"
shift || true

if [[ -z "$AUDIO_FILE" ]]; then
    echo "Usage: transcribe_large.sh <audio_file> [--translate]" >&2
    exit 1
fi

if [[ ! -f "$AUDIO_FILE" ]]; then
    echo "Error: File not found: $AUDIO_FILE" >&2
    exit 1
fi

# Convert to absolute path
AUDIO_FILE="$(cd "$(dirname "$AUDIO_FILE")" && pwd)/$(basename "$AUDIO_FILE")"

# Parse additional args
TRANSLATE=""
LANGUAGE=""
while [[ $# -gt 0 ]]; do
    case $1 in
        --translate|-t) TRANSLATE="--translate"; shift ;;
        --language|-l) LANGUAGE="--language $2"; shift 2 ;;
        *) shift ;;
    esac
done

echo "Transcribing with distil-large-v3 model (this may take a moment)..." >&2

# Use Python directly with the large model
/usr/bin/python3 << EOF
import sys
sys.path.insert(0, "$SCRIPT_DIR")
from transcriber import Transcriber

translation_mode = $([[ -n "$TRANSLATE" ]] && echo "True" || echo "False")
t = Transcriber(backend='mlx', model='distil-large-v3', translation_mode=translation_mode)
result = t.transcribe("$AUDIO_FILE")
print(result)
EOF
```

### scripts/transcriber.py

```python
#!/usr/bin/env python3
"""
Transcription Module for Clawdbot
Based on MLX Whisper examples

Supports multiple backends:
- MLX (Apple Silicon) - fastest local option
- OpenAI Whisper API - cloud
- Groq API - fast & cheap cloud
- Local faster-whisper - CPU-based local
"""

import logging
import os
import platform
import time
from typing import Optional

from dotenv import load_dotenv

logger = logging.getLogger(__name__)

# Check if running on Apple Silicon
IS_APPLE_SILICON = platform.system() == "Darwin" and platform.machine() == "arm64"

# Load environment variables
load_dotenv()

# Try to import OpenAI
try:
    from openai import OpenAI, OpenAIError
    OPENAI_AVAILABLE = True
except ImportError:
    OPENAI_AVAILABLE = False
    logger.debug("OpenAI package not available")

# Try to import Groq
try:
    from groq import Groq
    GROQ_AVAILABLE = True
except ImportError:
    GROQ_AVAILABLE = False
    logger.debug("Groq package not available")

# Try to import faster-whisper
try:
    from faster_whisper import WhisperModel
    FASTER_WHISPER_AVAILABLE = True
except ImportError:
    FASTER_WHISPER_AVAILABLE = False
    logger.debug("faster-whisper not available")

# Try to import lightning-whisper-mlx (Apple Silicon only)
MLX_AVAILABLE = False
if IS_APPLE_SILICON:
    try:
        from lightning_whisper_mlx import LightningWhisperMLX
        MLX_AVAILABLE = True
    except ImportError:
        logger.debug("lightning-whisper-mlx not available")


class TranscriptionError(Exception):
    """Custom exception for transcription errors."""
    pass


class Transcriber:
    """
    Transcribes audio files to text using various backends.
    
    Backends:
    - mlx: Lightning Whisper MLX (Apple Silicon, fastest)
    - openai: OpenAI Whisper API
    - groq: Groq Whisper API
    - local: faster-whisper (CPU)
    """

    MLX_MODEL_MAP = {
        'tiny': 'tiny',
        'base': 'base',
        'small': 'small',
        'medium': 'medium',
        'large': 'large-v3',
        'large-v3': 'large-v3',
        'turbo': 'distil-large-v3',
        'distil-large-v3': 'distil-large-v3',
    }

    def __init__(
        self,
        api_key: Optional[str] = None,
        backend: str = "auto",
        model: Optional[str] = None,
        max_retries: int = 3,
        timeout: int = 30,
        translation_mode: bool = False
    ):
        """
        Initialize transcriber.

        Args:
            api_key: API key (reads from env if None)
            backend: 'auto', 'mlx', 'openai', 'groq', or 'local'
            model: Model name (auto-selected if None)
            max_retries: Retry attempts for API backends
            timeout: Request timeout in seconds
            translation_mode: Translate to English instead of transcribe
        """
        # Auto-select backend
        if backend == "auto":
            if MLX_AVAILABLE:
                backend = "mlx"
            elif OPENAI_AVAILABLE and os.getenv('OPENAI_API_KEY'):
                backend = "openai"
            elif GROQ_AVAILABLE and os.getenv('GROQ_API_KEY'):
                backend = "groq"
            elif FASTER_WHISPER_AVAILABLE:
                backend = "local"
            else:
                raise ValueError("No transcription backend available. Install dependencies.")
        
        self.backend = backend.lower()
        self.translation_mode = translation_mode
        self.max_retries = max_retries
        self.timeout = timeout

        # Validate backend
        valid_backends = ['openai', 'groq', 'local', 'mlx']
        if self.backend not in valid_backends:
            raise ValueError(f"Invalid backend: {backend}. Choose from: {valid_backends}")

        # Translation mode not supported on Groq
        if self.translation_mode and self.backend == 'groq':
            raise ValueError("Translation mode not supported with Groq. Use OpenAI or local.")

        # Check availability
        if self.backend == 'mlx' and not MLX_AVAILABLE:
            if not IS_APPLE_SILICON:
                raise ValueError("MLX backend requires Apple Silicon")
            raise ValueError("MLX not available. Install: pip install lightning-whisper-mlx")
        
        if self.backend == 'openai' and not OPENAI_AVAILABLE:
            raise ValueError("OpenAI not available. Install: pip install openai")
        
        if self.backend == 'groq' and not GROQ_AVAILABLE:
            raise ValueError("Groq not available. Install: pip install groq")
        
        if self.backend == 'local' and not FASTER_WHISPER_AVAILABLE:
            raise ValueError("faster-whisper not available. Install: pip install faster-whisper")

        # Initialize backend
        self._init_backend(api_key, model)
        
        mode_str = "translation" if self.translation_mode else "transcription"
        logger.info(f"Transcriber ready: backend={self.backend}, model={self.model}, mode={mode_str}")

    def _init_backend(self, api_key: Optional[str], model: Optional[str]):
        """Initialize the selected backend."""
        
        if self.backend == 'mlx':
            model_name = model or os.getenv('CLAWD_WHISPER_MODEL', 'distil-large-v3')
            self.model = self.MLX_MODEL_MAP.get(model_name, 'distil-large-v3')
            self.api_key = None
            logger.info(f"Loading MLX model: {self.model}")
            self.client = LightningWhisperMLX(
                model=self.model,
                batch_size=12,
                quant=None
            )
            logger.info("MLX model loaded")
            
        elif self.backend == 'local':
            self.model = model or os.getenv('CLAWD_WHISPER_MODEL', 'base')
            self.api_key = None
            logger.info(f"Loading local model: {self.model}")
            self.client = WhisperModel(self.model, device='cpu', compute_type='int8')
            logger.info("Local model loaded")
            
        elif self.backend == 'openai':
            self.api_key = api_key or os.getenv('OPENAI_API_KEY')
            self.model = model or "whisper-1"
            if not self.api_key:
                raise ValueError("OpenAI API key required. Set OPENAI_API_KEY.")
            self.client = OpenAI(api_key=self.api_key)
            
        elif self.backend == 'groq':
            self.api_key = api_key or os.getenv('GROQ_API_KEY')
            self.model = model or "whisper-large-v3-turbo"
            if not self.api_key:
                raise ValueError("Groq API key required. Set GROQ_API_KEY.")
            self.client = Groq(api_key=self.api_key)

    def transcribe(
        self,
        audio_file_path: str,
        language: Optional[str] = None,
        prompt: Optional[str] = None
    ) -> str:
        """
        Transcribe audio file to text.

        Args:
            audio_file_path: Path to audio file
            language: ISO-639-1 language code (e.g., 'en', 'uk')
            prompt: Optional prompt to guide transcription style

        Returns:
            Transcribed text

        Raises:
            FileNotFoundError: If audio file doesn't exist
            TranscriptionError: If transcription fails
        """
        if not os.path.exists(audio_file_path):
            raise FileNotFoundError(f"Audio file not found: {audio_file_path}")

        file_size = os.path.getsize(audio_file_path)
        logger.info(f"Transcribing: {audio_file_path} ({file_size} bytes)")

        if self.backend == 'mlx':
            return self._transcribe_mlx(audio_file_path, language)
        elif self.backend == 'local':
            return self._transcribe_local(audio_file_path, language, prompt)
        else:
            return self._transcribe_api(audio_file_path, language, prompt)

    def _transcribe_mlx(self, audio_file_path: str, language: Optional[str]) -> str:
        """MLX backend transcription."""
        try:
            start_time = time.time()
            result = self.client.transcribe(
                audio_file_path,
                language=language if language else None,
            )
            text = result.get('text', '').strip()
            elapsed = time.time() - start_time
            logger.info(f"MLX transcription: {elapsed:.2f}s, {len(text)} chars")
            return text
        except Exception as e:
            logger.error(f"MLX error: {e}")
            raise TranscriptionError(f"MLX transcription failed: {e}")

    def _transcribe_local(self, audio_file_path: str, language: Optional[str], prompt: Optional[str]) -> str:
        """Local faster-whisper transcription."""
        try:
            start_time = time.time()
            task = "translate" if self.translation_mode else "transcribe"
            segments, _ = self.client.transcribe(
                audio_file_path,
                language=language,
                initial_prompt=prompt,
                task=task
            )
            text = " ".join([seg.text for seg in segments]).strip()
            elapsed = time.time() - start_time
            logger.info(f"Local transcription: {elapsed:.2f}s, {len(text)} chars")
            return text
        except Exception as e:
            logger.error(f"Local error: {e}")
            raise TranscriptionError(f"Local transcription failed: {e}")

    def _transcribe_api(self, audio_file_path: str, language: Optional[str], prompt: Optional[str]) -> str:
        """API backend transcription (OpenAI/Groq) with retries."""
        for attempt in range(1, self.max_retries + 1):
            try:
                start_time = time.time()
                
                with open(audio_file_path, 'rb') as audio_file:
                    if self.translation_mode and self.backend == 'openai':
                        response = self.client.audio.translations.create(
                            model=self.model,
                            file=audio_file,
                            prompt=prompt,
                            timeout=self.timeout
                        )
                    else:
                        response = self.client.audio.transcriptions.create(
                            model=self.model,
                            file=audio_file,
                            language=language,
                            prompt=prompt,
                            timeout=self.timeout
                        )
                
                text = response.text.strip()
                elapsed = time.time() - start_time
                logger.info(f"API transcription: {elapsed:.2f}s, {len(text)} chars")
                return text

            except Exception as e:
                logger.warning(f"Attempt {attempt} failed: {e}")
                
                # Don't retry auth errors
                if "authentication" in str(e).lower() or "api_key" in str(e).lower():
                    raise TranscriptionError(f"Authentication failed: {e}")
                
                if attempt < self.max_retries:
                    wait = 2 ** attempt
                    logger.info(f"Retrying in {wait}s...")
                    time.sleep(wait)
                else:
                    raise TranscriptionError(f"Failed after {self.max_retries} attempts: {e}")
        
        raise TranscriptionError("Transcription failed")

    def get_info(self) -> dict:
        """Get transcriber info for status endpoint."""
        return {
            "backend": self.backend,
            "model": self.model,
            "translation_mode": self.translation_mode,
            "apple_silicon": IS_APPLE_SILICON,
            "available_backends": {
                "mlx": MLX_AVAILABLE,
                "openai": OPENAI_AVAILABLE,
                "groq": GROQ_AVAILABLE,
                "local": FASTER_WHISPER_AVAILABLE,
            }
        }
```

### scripts/transcriber_cli.py

```python
#!/usr/bin/env python3
"""
Direct CLI for local-whisper transcription.
Used as fallback when daemon is not running.

Usage:
    python transcriber_cli.py <audio_file> [--translate] [--language XX] [--backend mlx]
"""

import argparse
import os
import sys

# Add scripts directory to path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from transcriber import Transcriber, TranscriptionError


def main():
    parser = argparse.ArgumentParser(description='Transcribe audio file')
    parser.add_argument('file', help='Audio file to transcribe')
    parser.add_argument('--translate', '-t', action='store_true', help='Translate to English')
    parser.add_argument('--language', '-l', help='Source language (ISO-639-1)')
    parser.add_argument('--backend', '-b', default='auto', help='Backend: auto, mlx, openai, groq, local')
    parser.add_argument('--model', '-m', help='Model name')
    parser.add_argument('--json', '-j', action='store_true', help='Output JSON')
    args = parser.parse_args()

    if not os.path.exists(args.file):
        print(f"Error: File not found: {args.file}", file=sys.stderr)
        sys.exit(1)

    try:
        transcriber = Transcriber(
            backend=args.backend,
            model=args.model,
            translation_mode=args.translate,
        )
        
        text = transcriber.transcribe(args.file, language=args.language)
        
        if args.json:
            import json
            print(json.dumps({
                "text": text,
                "backend": transcriber.backend,
                "model": transcriber.model,
            }))
        else:
            print(text)
            
    except TranscriptionError as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)
    except Exception as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == '__main__':
    main()
```

