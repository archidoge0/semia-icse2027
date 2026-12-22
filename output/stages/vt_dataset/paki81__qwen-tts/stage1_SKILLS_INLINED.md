---
name: qwen-tts
description: Local text-to-speech using Qwen3-TTS-12Hz-1.7B-CustomVoice. Use when generating audio from text, creating voice messages, or when TTS is requested. Supports 10 languages including Italian, 9 premium speaker voices, and instruction-based voice control (emotion, tone, style). Alternative to cloud-based TTS services like ElevenLabs. Runs entirely offline after initial model download.
---

# Qwen TTS

Local text-to-speech using Hugging Face's Qwen3-TTS-12Hz-1.7B-CustomVoice model.

## Quick Start

Generate speech from text:

```bash
scripts/tts.py "Ciao, come va?" -l Italian -o output.wav
```

With voice instruction (emotion/style):

```bash
scripts/tts.py "Sono felice!" -i "Parla con entusiasmo" -l Italian -o happy.wav
```

Different speaker:

```bash
scripts/tts.py "Hello world" -s Ryan -l English -o hello.wav
```

## Installation

**First-time setup** (one-time):

```bash
cd skills/public/qwen-tts
bash scripts/setup.sh
```

This creates a local virtual environment and installs `qwen-tts` package (~500MB).

**Note:** First synthesis downloads ~1.7GB model from Hugging Face automatically.

## Usage

```bash
scripts/tts.py [options] "Text to speak"
```

### Options

- `-o, --output PATH` - Output file path (default: qwen_output.wav)
- `-s, --speaker NAME` - Speaker voice (default: Vivian)
- `-l, --language LANG` - Language (default: Auto)
- `-i, --instruct TEXT` - Voice instruction (emotion, style, tone)
- `--list-speakers` - Show available speakers
- `--model NAME` - Model name (default: CustomVoice 1.7B)

### Examples

**Basic Italian speech:**
```bash
scripts/tts.py "Benvenuto nel futuro del text-to-speech" -l Italian -o welcome.wav
```

**With emotion/instruction:**
```bash
scripts/tts.py "Sono molto felice di vederti!" -i "Parla con entusiasmo e gioia" -l Italian -o happy.wav
```

**Different speaker:**
```bash
scripts/tts.py "Hello, nice to meet you" -s Ryan -l English -o ryan.wav
```

**List available speakers:**
```bash
scripts/tts.py --list-speakers
```

## Available Speakers

The CustomVoice model includes 9 premium voices:

| Speaker | Language | Description |
|---------|----------|-------------|
| Vivian | Chinese | Bright, slightly edgy young female |
| Serena | Chinese | Warm, gentle young female |
| Uncle_Fu | Chinese | Seasoned male, low mellow timbre |
| Dylan | Chinese (Beijing) | Youthful Beijing male, clear |
| Eric | Chinese (Sichuan) | Lively Chengdu male, husky |
| Ryan | English | Dynamic male, rhythmic |
| Aiden | English | Sunny American male |
| Ono_Anna | Japanese | Playful female, light nimble |
| Sohee | Korean | Warm female, rich emotion |

**Recommendation:** Use each speaker's native language for best quality, though all speakers support all 10 languages (Chinese, English, Japanese, Korean, German, French, Russian, Portuguese, Spanish, Italian).

## Voice Instructions

Use `-i, --instruct` to control emotion, tone, and style:

**Italian examples:**
- `"Parla con entusiasmo"`
- `"Tono serio e professionale"`
- `"Voce calma e rilassante"`
- `"Leggi come un narratore"`

**English examples:**
- `"Speak with excitement"`
- `"Very happy and energetic"`
- `"Calm and soothing voice"`
- `"Read like a narrator"`

## Integration with OpenClaw

The script outputs the audio file path to stdout (last line), making it compatible with OpenClaw's TTS workflow:

```bash
# OpenClaw captures the output path
cd skills/public/qwen-tts
OUTPUT=$(scripts/tts.py "Ciao" -s Vivian -l Italian -o /tmp/audio.wav 2>/dev/null)
# OUTPUT = /tmp/audio.wav
```

## Performance

- **GPU (CUDA):** ~1-3 seconds for short phrases
- **CPU:** ~10-30 seconds for short phrases  
- **Model size:** ~1.7GB (auto-downloads on first run)
- **Venv size:** ~500MB (installed dependencies)

## Troubleshooting

**Setup fails:**
```bash
# Ensure Python 3.10-3.12 is available
python3.12 --version

# Re-run setup
cd skills/public/qwen-tts
rm -rf venv
bash scripts/setup.sh
```

**Model download slow/fails:**
```bash
# Use mirror (China mainland)
export HF_ENDPOINT=https://hf-mirror.com
scripts/tts.py "Test" -o test.wav
```

**Out of memory (GPU):**
The model automatically falls back to CPU if GPU memory insufficient.

**Audio quality issues:**
- Try different speaker: `--list-speakers`
- Add instruction: `-i "Speak clearly and slowly"`
- Check language matches text: `-l Italian` for Italian text

## Model Details

- **Model:** Qwen/Qwen3-TTS-12Hz-1.7B-CustomVoice
- **Source:** Hugging Face (https://huggingface.co/Qwen/Qwen3-TTS-12Hz-1.7B-CustomVoice)
- **License:** Check model card for current license terms
- **Sample Rate:** 16kHz
- **Output Format:** WAV (uncompressed)

## [Additional Markdown]

### MAC_SERVER.md

# Qwen-TTS Server on Mac

Run Qwen-TTS as HTTP server on your Mac (192.168.188.177) for remote TTS.

## Setup on Mac

### 1. Install Dependencies

```bash
# Create Python virtual environment
python3 -m venv ~/qwen-tts-server
source ~/qwen-tts-server/bin/activate

# Install packages
pip install qwen-tts soundfile fastapi uvicorn
```

### 2. Copy Server Script

Transfer `scripts/server.py` to your Mac, or download from this machine:

```bash
# On Mac
scp brewuser@clawd:/path/to/qwen-tts/scripts/server.py ~/qwen-tts-server/
```

### 3. Start Server

```bash
# Activate venv
source ~/qwen-tts-server/bin/activate

# Run server (binds to all interfaces)
python3 ~/qwen-tts-server/server.py --host 0.0.0.0 --port 8765 --preload

# Or with custom model
python3 ~/qwen-tts-server/server.py --model Qwen/Qwen3-TTS-12Hz-1.7B-CustomVoice --preload
```

**Options:**
- `--host 0.0.0.0` - Listen on all interfaces
- `--port 8765` - Port number
- `--preload` - Load model on startup (recommended)
- `--model NAME` - Model to use (0.6B or 1.7B)

### 4. Verify Server Running

Open in browser: http://192.168.188.177:8765

Or test with curl:
```bash
curl http://192.168.188.177:8765
# Should return: {"status":"ok","model":"...","device":"..."}
```

## Client Configuration (on clawd)

### Option 1: Environment Variable (recommended)

Add to OpenClaw config:

```json
{
  "skills": {
    "entries": {
      "qwen-tts": {
        "enabled": true,
        "env": {
          "QWEN_TTS_REMOTE": "http://192.168.188.177:8765",
          "QWEN_TTS_SPEAKER": "Vivian",
          "QWEN_TTS_LANGUAGE": "Italian"
        }
      }
    }
  }
}
```

### Option 2: Command Line

```bash
scripts/tts.py "Ciao!" --remote http://192.168.188.177:8765 -o audio.wav
```

### Option 3: Export Variable

```bash
export QWEN_TTS_REMOTE=http://192.168.188.177:8765
scripts/tts.py "Ciao!" -o audio.wav
```

## Testing

On clawd machine:

```bash
cd /path/to/qwen-tts
scripts/tts.py "Test remoto dal Mac" --remote http://192.168.188.177:8765 -l Italian -o /tmp/test.wav
```

Should output: `/tmp/test.wav`

## API Reference

### POST /tts

Generate speech from text.

**Request:**
```json
{
  "text": "Text to synthesize",
  "language": "Italian",
  "speaker": "Vivian",
  "instruct": "Optional instruction",
  "model": "Qwen/Qwen3-TTS-12Hz-0.6B-CustomVoice"
}
```

**Response:** WAV audio file (audio/wav)

### GET /speakers

List available speakers.

**Response:**
```json
{
  "speakers": {
    "Vivian": {
      "lang": "Chinese",
      "desc": "Bright, slightly edgy young female"
    },
    ...
  }
}
```

### GET /

Health check.

**Response:**
```json
{
  "status": "ok",
  "model": "Qwen/Qwen3-TTS-12Hz-0.6B-CustomVoice",
  "device": "mps"
}
```

## Performance

**Mac with M-series (MPS):**
- Model load: ~5-10 seconds (first time only)
- Synthesis: ~1-3 seconds per phrase
- Memory: ~2-4GB (depends on model)

**Recommended:**
- Use 0.6B model for faster responses
- Use 1.7B model for better quality (if RAM permits)
- Keep server running (fast responses after first load)

## Autostart (Optional)

### Using launchd (Mac)

Create `~/Library/LaunchAgents/com.qwen.tts.plist`:

```xml
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0">
<dict>
    <key>Label</key>
    <string>com.qwen.tts</string>
    <key>ProgramArguments</key>
    <array>
        <string>/Users/YOUR_USER/qwen-tts-server/bin/python3</string>
        <string>/Users/YOUR_USER/qwen-tts-server/server.py</string>
        <string>--host</string>
        <string>0.0.0.0</string>
        <string>--port</string>
        <string>8765</string>
        <string>--preload</string>
    </array>
    <key>RunAtLoad</key>
    <true/>
    <key>KeepAlive</key>
    <true/>
    <key>StandardOutPath</key>
    <string>/tmp/qwen-tts.log</string>
    <key>StandardErrorPath</key>
    <string>/tmp/qwen-tts.error.log</string>
</dict>
</plist>
```

Load:
```bash
launchctl load ~/Library/LaunchAgents/com.qwen.tts.plist
```

## Troubleshooting

**Server not accessible:**
- Check Mac firewall settings
- Verify server is listening: `lsof -i :8765`
- Test locally on Mac first: `curl http://localhost:8765`

**Model download slow:**
- First run downloads ~600MB (0.6B) or ~1.7GB (1.7B)
- Wait for completion, then restart server

**Out of memory:**
- Use 0.6B model instead of 1.7B
- Close other applications
- Check Activity Monitor for memory usage

### README.md

# Qwen3-TTS Skill

Local text-to-speech using Qwen3-TTS-12Hz-1.7B-CustomVoice model.

## Installation

```bash
cd /home/brewuser/.nvm/versions/node/v24.13.0/lib/node_modules/clawdbot/skills/public/qwen-tts
bash scripts/setup.sh
```

This will:
- Create a Python 3.12 virtual environment in `./venv`
- Install `qwen-tts` package and dependencies (~500MB)
- First synthesis auto-downloads ~1.7GB model

## Quick Test

```bash
scripts/tts.py "Ciao, questo è un test!" -l Italian -o test.wav
```

Play the audio:
```bash
aplay test.wav  # Linux
# or
ffplay test.wav  # Cross-platform
```

## Usage

See `SKILL.md` for complete documentation.

**Basic:**
```bash
scripts/tts.py "Your text" -l Italian -o output.wav
```

**List speakers:**
```bash
scripts/tts.py --list-speakers
```

**With emotion:**
```bash
scripts/tts.py "Sono felice!" -i "Parla con entusiasmo" -l Italian
```

## Integration with OpenClaw

The skill is automatically available to OpenClaw once installed. OpenClaw can call:

```bash
cd skills/public/qwen-tts && scripts/tts.py "Text" -l Italian -o /tmp/audio.wav
```

Output path is printed to stdout (last line).

## Requirements

- Python 3.10-3.12 (tested with 3.12)
- ~2.2GB disk space (500MB venv + 1.7GB model)
- GPU recommended (CPU works but slower)

## License

Uses Qwen3-TTS under Apache 2.0 license. Check model card for details:
https://huggingface.co/Qwen/Qwen3-TTS-12Hz-1.7B-CustomVoice

### VOICEDESIGN.md

# Qwen-TTS VoiceDesign Guide

## Voice Control

VoiceDesign permette di **descrivere la voce desiderata in linguaggio naturale**.

### Voice Presets

Wrapper `qwen-speak` con preset veloci:

```bash
scripts/qwen-speak "Text" [preset] [instruction]
```

**Preset disponibili:**

| Preset | Descrizione |
|--------|-------------|
| `female` | Voce femminile calda e gentile (default) |
| `male` | Voce maschile profonda e autorevole |
| `cheerful` | Voce femminile allegra ed energica |
| `narrator` | Narratore calmo e professionale |
| `child` | Voce bambino giocosa |
| `elderly` | Voce anziana saggia |

**Esempi:**
```bash
# Voce femminile
scripts/qwen-speak "Ciao Pasquale" female

# Voce maschile
scripts/qwen-speak "Attenzione, messaggio importante" male

# Narratore
scripts/qwen-speak "C'era una volta..." narrator

# Con emozione
scripts/qwen-speak "Sono felicissimo!" cheerful "with enthusiasm"

# Lento e chiaro
scripts/qwen-speak "Questo è importante" male "speak slowly and clearly"
```

### Custom Voice Descriptions

Per controllo totale, usa descrizioni personalizzate:

```bash
venv/bin/python3 scripts/tts-voicedesign.py \
  "Your text" \
  --remote http://192.168.188.177:8765 \
  -v "A deep, gravelly male voice with Italian accent" \
  -i "speak with sadness"
```

**Componenti descrizione voce:**

1. **Età:** young / middle-aged / elderly / child
2. **Genere:** male / female  
3. **Tono:** warm / deep / bright / soft / gravelly
4. **Carattere:** gentle / authoritative / cheerful / calm / playful
5. **Lingua/Accento:** Italian / with Italian accent
6. **Qualità:** clear pronunciation / smooth / raspy

**Esempi descrizioni:**

```
"A young energetic Italian female voice with bright tone"
"A middle-aged authoritative male voice with deep gravelly tone"  
"An elderly wise Italian male voice with calm pronunciation"
"A cheerful playful child voice"
"A warm soothing female voice for meditation"
"A professional Italian narrator with clear enunciation"
```

### Instructions (Stile/Emozione)

Istruzioni aggiuntive per controllare **come** parla:

**Emozioni:**
- `"with enthusiasm"` / `"with excitement"`
- `"with sadness"` / `"with melancholy"`
- `"angry tone"` / `"with anger"`
- `"with joy"` / `"happily"`
- `"with fear"` / `"nervously"`
- `"calmly"` / `"with serenity"`

**Ritmo:**
- `"speak slowly"` / `"speak slowly and clearly"`
- `"speak fast"` / `"speak quickly"`
- `"speak rhythmically"`
- `"with pauses"`

**Stile:**
- `"whisper softly"` / `"in a whisper"`
- `"shout loudly"` / `"yelling"`
- `"with emphasis on important words"`
- `"like reading a story"` / `"like a narrator"`
- `"in a dramatic way"`

**Combinazioni:**
```bash
scripts/qwen-speak "Attenzione!" male "speak slowly with emphasis"
scripts/qwen-speak "Ti amo" female "whisper softly with emotion"
scripts/qwen-speak "Corri!" child "shout loudly with excitement"
```

## Uso da OpenClaw

Quando chiedi audio a Loop, specifica stile e voce:

**Esempi richieste:**

> "Loop, audio con voce maschile profonda: Attenzione, zona riservata"

> "Loop, crea un messaggio vocale allegro: Buon compleanno!"

> "Loop, narratore calmo: C'era una volta in un piccolo paese..."

> "Loop, voce femminile sussurrata: Ti penso sempre"

> "Loop, voce bambino entusiasta: È il mio compleanno!"

Loop traduce automaticamente in parametri per VoiceDesign.

## Voice Cloning

⚠️ **Voice cloning richiede modello Base** (non VoiceDesign).

Se vuoi clonare la tua voce:

1. Cambia modello sul server Mac: `Qwen/Qwen3-TTS-12Hz-1.7B-Base`
2. Registra 3-10 secondi di audio pulito
3. Usa come riferimento:

```bash
venv/bin/python3 scripts/tts.py \
  "Text with cloned voice" \
  --remote http://192.168.188.177:8765 \
  --voice-sample /path/to/voice.wav
```

**Non disponibile con VoiceDesign attuale** - ma puoi descrivere una voce simile alla tua!

## Troubleshooting

**Audio monotono:**
- Aggiungi instruction: `"with emotion and varied tone"`
- Usa descrizione più espressiva: `"energetic"`, `"dramatic"`

**Voce non convincente:**
- Sii più specifico nella descrizione
- Combina più caratteristiche
- Esempio: invece di solo `"male"` → `"A middle-aged authoritative Italian male voice with clear pronunciation"`

**Troppo lento/veloce:**
- Aggiungi instruction: `"speak faster"` / `"speak slowly"`

**Server non risponde:**
- Verifica server attivo: `curl http://192.168.188.177:8765/`
- Controlla log server sul Mac

### references/README.md

# References Directory

This directory is reserved for future extensions and reference materials.

## Future Features

### Voice Cloning (requires Base model)
To use custom voice cloning, you need `Qwen3-TTS-12Hz-1.7B-Base` model instead of CustomVoice.

Example (once implemented):
```bash
# Record 3-10 seconds of target voice
# Then use it for cloning
scripts/qwen_tts.py "Text" --model Qwen/Qwen3-TTS-12Hz-1.7B-Base --voice-clone sample.wav
```

### Custom Speaker Profiles
Store frequently used voice instruction templates here for consistency.

Example `references/italian_narrator.txt`:
```
Leggi come un narratore esperto, con voce calma e ritmo moderato. 
Pronuncia chiaramente ogni parola, enfatizzando i punti chiave.
```

Use with:
```bash
INSTRUCT=$(cat references/italian_narrator.txt)
scripts/qwen_tts.py "Il testo da leggere" -i "$INSTRUCT"
```


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "paki81",
  "slug": "qwen-tts",
  "displayName": "Qwen3-tts",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770109651955,
    "commit": "https://github.com/clawdbot/skills/commit/b8f6ecff14cdc62261655755e37d39524ab28505"
  },
  "history": []
}
```

### scripts/server.py

```python
#!/usr/bin/env python3
"""
Qwen-TTS HTTP Server

Run this on your Mac to serve TTS via HTTP API.

Installation:
  pip install qwen-tts soundfile fastapi uvicorn

Usage:
  python3 server.py --host 0.0.0.0 --port 8765

API:
  POST /tts
  Body: {
    "text": "Text to speak",
    "language": "Italian",
    "speaker": "Vivian",
    "instruct": "Optional instruction"
  }
  Returns: WAV audio file
"""

import argparse
import io
import sys
from pathlib import Path

try:
    import torch
    import soundfile as sf
    from qwen_tts import Qwen3TTSModel
    from fastapi import FastAPI, HTTPException
    from fastapi.responses import StreamingResponse
    from pydantic import BaseModel
    import uvicorn
except ImportError as e:
    print(f"Error: Missing dependency: {e}", file=sys.stderr)
    print("\nInstall with:", file=sys.stderr)
    print("  pip install qwen-tts soundfile fastapi uvicorn", file=sys.stderr)
    sys.exit(1)


# Request model
class TTSRequest(BaseModel):
    text: str
    language: str = "Auto"
    speaker: str = "Vivian"
    instruct: str = ""
    model: str = "Qwen/Qwen3-TTS-12Hz-0.6B-CustomVoice"


# Global model (loaded once)
tts_model = None
current_model_name = None


def load_model(model_name: str):
    """Load TTS model (cached globally)."""
    global tts_model, current_model_name
    
    if tts_model is not None and current_model_name == model_name:
        return tts_model
    
    print(f"Loading model: {model_name}...", file=sys.stderr)
    
    # Determine device
    if torch.cuda.is_available():
        device = "cuda:0"
        dtype = torch.bfloat16
        attn_impl = "flash_attention_2"
    elif torch.backends.mps.is_available():
        device = "mps"
        dtype = torch.float32  # Use float32 on MPS (float16 has numerical issues)
        attn_impl = "eager"
    else:
        device = "cpu"
        dtype = torch.float32
        attn_impl = "eager"
    
    try:
        tts_model = Qwen3TTSModel.from_pretrained(
            model_name,
            device_map=device,
            dtype=dtype,
            attn_implementation=attn_impl,
        )
        current_model_name = model_name
        print(f"Model loaded on {device}", file=sys.stderr)
        return tts_model
    except Exception as e:
        print(f"Error loading model: {e}", file=sys.stderr)
        raise


# FastAPI app
app = FastAPI(title="Qwen-TTS Server", version="1.0")


@app.get("/")
def root():
    """Health check."""
    return {
        "status": "ok",
        "model": current_model_name or "not loaded",
        "device": "cuda" if torch.cuda.is_available() else "mps" if torch.backends.mps.is_available() else "cpu"
    }


@app.get("/speakers")
def list_speakers():
    """List available speakers."""
    speakers = {
        "Vivian": {"lang": "Chinese", "desc": "Bright, slightly edgy young female"},
        "Serena": {"lang": "Chinese", "desc": "Warm, gentle young female"},
        "Uncle_Fu": {"lang": "Chinese", "desc": "Seasoned male, low mellow timbre"},
        "Dylan": {"lang": "Chinese (Beijing)", "desc": "Youthful Beijing male, clear"},
        "Eric": {"lang": "Chinese (Sichuan)", "desc": "Lively Chengdu male, husky"},
        "Ryan": {"lang": "English", "desc": "Dynamic male, rhythmic"},
        "Aiden": {"lang": "English", "desc": "Sunny American male"},
        "Ono_Anna": {"lang": "Japanese", "desc": "Playful female, light nimble"},
        "Sohee": {"lang": "Korean", "desc": "Warm female, rich emotion"},
    }
    return {"speakers": speakers}


@app.post("/tts")
def synthesize(request: TTSRequest):
    """
    Generate speech from text.
    
    Returns WAV audio file.
    """
    try:
        # Load model
        model = load_model(request.model)
        
        # Generate speech
        print(f"Synthesizing: {request.text[:60]}...", file=sys.stderr)
        wavs, sr = model.generate_custom_voice(
            text=request.text,
            language=request.language,
            speaker=request.speaker,
            instruct=request.instruct if request.instruct else None,
        )
        
        # Convert to WAV bytes
        buffer = io.BytesIO()
        sf.write(buffer, wavs[0], sr, format='WAV')
        buffer.seek(0)
        
        print(f"Generated {len(buffer.getvalue())} bytes", file=sys.stderr)
        
        return StreamingResponse(
            buffer,
            media_type="audio/wav",
            headers={
                "Content-Disposition": "attachment; filename=speech.wav"
            }
        )
        
    except Exception as e:
        print(f"Error: {e}", file=sys.stderr)
        raise HTTPException(status_code=500, detail=str(e))


def main():
    parser = argparse.ArgumentParser(description="Qwen-TTS HTTP Server")
    parser.add_argument("--host", default="0.0.0.0", help="Host to bind")
    parser.add_argument("--port", type=int, default=8765, help="Port to bind")
    parser.add_argument("--model", default="Qwen/Qwen3-TTS-12Hz-0.6B-CustomVoice",
                       help="Model to preload")
    parser.add_argument("--preload", action="store_true",
                       help="Preload model on startup")
    
    args = parser.parse_args()
    
    # Preload model if requested
    if args.preload:
        print(f"Preloading model: {args.model}")
        load_model(args.model)
    
    print(f"Starting Qwen-TTS server on {args.host}:{args.port}")
    print(f"API: http://{args.host}:{args.port}/docs")
    
    uvicorn.run(app, host=args.host, port=args.port)


if __name__ == "__main__":
    main()
```

### scripts/setup.sh

```shell
#!/usr/bin/env bash
# Setup script for Qwen3-TTS skill
# Run this manually to create the virtual environment and install dependencies

set -e

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
SKILL_DIR="$(dirname "$SCRIPT_DIR")"
VENV_DIR="$SKILL_DIR/venv"

echo "🔧 Qwen3-TTS Setup"
echo "=================="
echo

# Check Python version
PYTHON_CMD=""
for cmd in python3.12 python3.11 python3.10 python3; do
    if command -v "$cmd" &> /dev/null; then
        VERSION=$($cmd --version 2>&1 | grep -oP '\d+\.\d+')
        MAJOR=$(echo "$VERSION" | cut -d. -f1)
        MINOR=$(echo "$VERSION" | cut -d. -f2)
        
        if [ "$MAJOR" -eq 3 ] && [ "$MINOR" -ge 10 ] && [ "$MINOR" -le 12 ]; then
            PYTHON_CMD="$cmd"
            echo "✓ Found suitable Python: $cmd ($VERSION)"
            break
        fi
    fi
done

if [ -z "$PYTHON_CMD" ]; then
    echo "❌ Error: Python 3.10-3.12 required (onnxruntime compatibility)"
    echo "   Current python3: $(python3 --version 2>&1)"
    exit 1
fi

# Create virtual environment
if [ -d "$VENV_DIR" ]; then
    echo "⚠️  Virtual environment already exists at: $VENV_DIR"
    read -p "Remove and recreate? (y/N): " -n 1 -r
    echo
    if [[ $REPLY =~ ^[Yy]$ ]]; then
        rm -rf "$VENV_DIR"
    else
        echo "Keeping existing venv. Run with --force to override."
        exit 0
    fi
fi

echo "📦 Creating virtual environment..."
$PYTHON_CMD -m venv "$VENV_DIR"

# Activate and install
echo "📥 Installing dependencies..."
source "$VENV_DIR/bin/activate"

# Upgrade pip first
pip install --upgrade pip setuptools wheel

# Install qwen-tts and dependencies
echo "   Installing qwen-tts (this may take several minutes)..."
pip install qwen-tts soundfile

echo
echo "✅ Setup complete!"
echo
echo "Virtual environment created at:"
echo "  $VENV_DIR"
echo
echo "Test with:"
echo "  scripts/qwen_tts.py \"Ciao, questo è un test\" -o test.wav"
echo
```

### scripts/tts-voicedesign.py

```python
#!/usr/bin/env python3
"""
Qwen3-TTS VoiceDesign Client

Usage:
  tts-voicedesign.py [options] "Text to speak"

Options:
  -o, --output PATH        Output file path (default: qwen_output.wav)
  -v, --voice TEXT         Voice description (default: warm gentle Italian female)
  -l, --language LANG      Language (default: Italian)
  -i, --instruct TEXT      Additional instructions (e.g., "speak slowly")
  --remote URL             Remote server URL (required)
  --help                   Show this help message

Environment:
  QWEN_TTS_REMOTE          Default remote server URL

Examples:
  tts-voicedesign.py "Ciao Pasquale!" --remote http://192.168.188.177:8765
  tts-voicedesign.py "Hello world" -v "deep authoritative male voice" -l English
  tts-voicedesign.py "Buongiorno" -i "speak with enthusiasm" --remote http://192.168.188.177:8765
"""

import argparse
import sys
import os
from pathlib import Path

try:
    import requests
except ImportError:
    print("❌ Error: requests module required", file=sys.stderr)
    print("   pip install requests", file=sys.stderr)
    sys.exit(1)


DEFAULT_VOICE = "A warm, gentle young Italian female voice with clear pronunciation"


def synthesize(remote_url, text, voice_desc, language, instruct, output_path):
    """Synthesize speech using VoiceDesign server."""
    print(f"🌐 Server: {remote_url}", file=sys.stderr)
    print(f"🎙️  Voice: {voice_desc[:60]}...", file=sys.stderr)
    
    try:
        response = requests.post(
            f"{remote_url}/tts",
            json={
                "text": text,
                "language": language,
                "voice_description": voice_desc,
                "instruct": instruct
            },
            timeout=180
        )
        
        if response.status_code != 200:
            print(f"❌ Server error: {response.status_code}", file=sys.stderr)
            print(response.text, file=sys.stderr)
            sys.exit(1)
        
        # Save audio
        output_path = Path(output_path).expanduser().resolve()
        output_path.parent.mkdir(parents=True, exist_ok=True)
        
        with open(output_path, 'wb') as f:
            f.write(response.content)
        
        print(f"✅ Audio saved: {output_path}", file=sys.stderr)
        print(str(output_path))
        
    except requests.exceptions.RequestException as e:
        print(f"❌ Connection error: {e}", file=sys.stderr)
        print(f"   Is server running at {remote_url}?", file=sys.stderr)
        sys.exit(1)


def main():
    parser = argparse.ArgumentParser(
        description="Qwen3-TTS VoiceDesign Client",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog=__doc__
    )
    
    parser.add_argument("text", help="Text to synthesize")
    parser.add_argument("-o", "--output", default="qwen_output.wav",
                       help="Output audio file path")
    parser.add_argument("-v", "--voice", default=DEFAULT_VOICE,
                       help="Voice description")
    parser.add_argument("-l", "--language", default="Italian",
                       help="Language (default: Italian)")
    parser.add_argument("-i", "--instruct", default="",
                       help="Additional instructions")
    parser.add_argument("--remote",
                       default=os.environ.get("QWEN_TTS_REMOTE"),
                       help="Remote server URL (required)")
    
    args = parser.parse_args()
    
    if not args.remote:
        print("❌ Error: --remote URL required", file=sys.stderr)
        print("   Or set: export QWEN_TTS_REMOTE=http://192.168.188.177:8765", file=sys.stderr)
        sys.exit(1)
    
    synthesize(
        remote_url=args.remote,
        text=args.text,
        voice_desc=args.voice,
        language=args.language,
        instruct=args.instruct,
        output_path=args.output
    )


if __name__ == "__main__":
    main()
```

### scripts/tts.py

```python
#!/usr/bin/env python3
"""
Qwen3-TTS: Local or Remote Text-to-Speech

Usage:
  tts.py [options] "Text to speak"

Options:
  -o, --output PATH        Output file path (default: qwen_output.wav)
  -s, --speaker NAME       Speaker voice (default: Vivian) - see --list-speakers
  -l, --language LANG      Language (default: Auto) - Auto/Chinese/English/Italian/etc.
  -i, --instruct TEXT      Voice instruction (emotion, style)
  --remote URL             Use remote server (e.g., http://192.168.188.177:8765)
  --list-speakers          List available speakers and exit
  --model NAME             Model name (default: Qwen/Qwen3-TTS-12Hz-0.6B-CustomVoice)
  --help                   Show this help message

Environment:
  QWEN_TTS_REMOTE          Default remote server URL
  QWEN_TTS_SPEAKER         Default speaker
  QWEN_TTS_LANGUAGE        Default language

Examples:
  tts.py "Ciao, come va?" -s Vivian -l Italian
  tts.py "Hello world" --remote http://192.168.188.177:8765
  tts.py "Sono felice!" -i "Parla con entusiasmo" -l Italian
"""

import argparse
import sys
import os
from pathlib import Path

# Find venv Python and re-exec if needed
SCRIPT_DIR = Path(__file__).parent
VENV_PYTHON = SCRIPT_DIR.parent / "venv" / "bin" / "python"

# Always use venv if available and not already active
if not os.environ.get("QWEN_TTS_VENV_ACTIVE") and VENV_PYTHON.exists():
    os.environ["QWEN_TTS_VENV_ACTIVE"] = "1"
    os.execv(str(VENV_PYTHON), [str(VENV_PYTHON)] + sys.argv)

# Check for remote mode
REMOTE_URL = os.environ.get("QWEN_TTS_REMOTE")

# Import dependencies based on mode
if REMOTE_URL or "--remote" in sys.argv:
    # Remote mode: only need requests
    try:
        import requests
    except ImportError:
        print("❌ Error: requests module required for remote mode", file=sys.stderr)
        print("   Run: venv/bin/pip install requests", file=sys.stderr)
        sys.exit(1)
else:
    # Local mode: need full TTS stack
    if not VENV_PYTHON.parent.parent.exists():
        print("❌ Error: Virtual environment not found!", file=sys.stderr)
        print(f"   Expected at: {VENV_PYTHON.parent.parent}", file=sys.stderr)
        print("", file=sys.stderr)
        print("Run setup first:", file=sys.stderr)
        print(f"   cd {SCRIPT_DIR.parent}", file=sys.stderr)
        print("   bash scripts/setup.sh", file=sys.stderr)
        sys.exit(1)
    
    try:
        import torch
        import soundfile as sf
        from qwen_tts import Qwen3TTSModel
    except ImportError as e:
        print(f"❌ Error: Missing dependency: {e}", file=sys.stderr)
        print("", file=sys.stderr)
        print("Run setup to install dependencies:", file=sys.stderr)
        print("   bash scripts/setup.sh", file=sys.stderr)
        sys.exit(1)

# Speaker information
SPEAKERS = {
    "Vivian": {"lang": "Chinese", "desc": "Bright, slightly edgy young female"},
    "Serena": {"lang": "Chinese", "desc": "Warm, gentle young female"},
    "Uncle_Fu": {"lang": "Chinese", "desc": "Seasoned male, low mellow timbre"},
    "Dylan": {"lang": "Chinese (Beijing)", "desc": "Youthful Beijing male, clear natural"},
    "Eric": {"lang": "Chinese (Sichuan)", "desc": "Lively Chengdu male, husky bright"},
    "Ryan": {"lang": "English", "desc": "Dynamic male, strong rhythmic"},
    "Aiden": {"lang": "English", "desc": "Sunny American male, clear midrange"},
    "Ono_Anna": {"lang": "Japanese", "desc": "Playful female, light nimble"},
    "Sohee": {"lang": "Korean", "desc": "Warm female, rich emotion"},
}

def list_speakers():
    """Print available speakers and their descriptions."""
    print("Available Speakers:")
    print("=" * 70)
    for name, info in SPEAKERS.items():
        print(f"  {name:12} ({info['lang']:20}) - {info['desc']}")
    print()
    print("Supported Languages:")
    print("  Auto, Chinese, English, Japanese, Korean, German, French,")
    print("  Russian, Portuguese, Spanish, Italian")


def synthesize_remote(remote_url, text, speaker, language, instruct, model, output_path):
    """Synthesize speech using remote server."""
    print(f"🌐 Using remote server: {remote_url}", file=sys.stderr)
    
    try:
        response = requests.post(
            f"{remote_url}/tts",
            json={
                "text": text,
                "speaker": speaker,
                "language": language,
                "instruct": instruct,
                "model": model
            },
            timeout=120
        )
        
        if response.status_code != 200:
            print(f"❌ Server error: {response.status_code}", file=sys.stderr)
            print(response.text, file=sys.stderr)
            sys.exit(1)
        
        # Save audio
        output_path = Path(output_path).expanduser().resolve()
        output_path.parent.mkdir(parents=True, exist_ok=True)
        
        with open(output_path, 'wb') as f:
            f.write(response.content)
        
        print(f"✅ Audio saved: {output_path}", file=sys.stderr)
        print(str(output_path))
        
    except requests.exceptions.RequestException as e:
        print(f"❌ Connection error: {e}", file=sys.stderr)
        print(f"   Is server running at {remote_url}?", file=sys.stderr)
        sys.exit(1)


def main():
    parser = argparse.ArgumentParser(
        description="Qwen3-TTS: Local or remote text-to-speech",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog=__doc__
    )
    
    parser.add_argument("text", nargs="?", help="Text to synthesize")
    parser.add_argument("-o", "--output", default="qwen_output.wav",
                       help="Output audio file path")
    parser.add_argument("-s", "--speaker", 
                       default=os.environ.get("QWEN_TTS_SPEAKER", "Vivian"),
                       help="Speaker voice (default: Vivian)")
    parser.add_argument("-l", "--language",
                       default=os.environ.get("QWEN_TTS_LANGUAGE", "Auto"),
                       help="Language (default: Auto)")
    parser.add_argument("-i", "--instruct", default="",
                       help="Voice instruction (emotion, style)")
    parser.add_argument("--remote",
                       default=os.environ.get("QWEN_TTS_REMOTE"),
                       help="Remote server URL (e.g., http://192.168.188.177:8765)")
    parser.add_argument("--list-speakers", action="store_true",
                       help="List available speakers")
    parser.add_argument("--model", default="Qwen/Qwen3-TTS-12Hz-0.6B-CustomVoice",
                       help="Model name")
    
    args = parser.parse_args()
    
    # Handle --list-speakers
    if args.list_speakers:
        list_speakers()
        sys.exit(0)
    
    # Require text
    if not args.text:
        parser.error("text argument required (or use --list-speakers)")
    
    # Validate speaker
    if args.speaker not in SPEAKERS:
        print(f"❌ Error: Unknown speaker '{args.speaker}'", file=sys.stderr)
        print(f"   Available: {', '.join(SPEAKERS.keys())}", file=sys.stderr)
        print("   Use --list-speakers for details", file=sys.stderr)
        sys.exit(1)
    
    # Remote mode
    if args.remote:
        synthesize_remote(
            remote_url=args.remote,
            text=args.text,
            speaker=args.speaker,
            language=args.language,
            instruct=args.instruct,
            model=args.model,
            output_path=args.output
        )
        return
    
    # Local mode - Load model
    print(f"🔄 Loading {args.model}...", file=sys.stderr)
    print(f"   (First run downloads ~1.7GB)", file=sys.stderr)
    
    try:
        # Determine device and dtype
        device = "cuda:0" if torch.cuda.is_available() else "cpu"
        dtype = torch.bfloat16 if device != "cpu" else torch.float32
        
        # Flash attention if available (CUDA only)
        attn_impl = "flash_attention_2" if device != "cpu" else "eager"
        
        model = Qwen3TTSModel.from_pretrained(
            args.model,
            device_map=device,
            dtype=dtype,
            attn_implementation=attn_impl,
        )
        print(f"✓ Model loaded on {device}", file=sys.stderr)
    except Exception as e:
        print(f"❌ Error loading model: {e}", file=sys.stderr)
        sys.exit(1)
    
    # Generate speech
    print(f"🎙️  Generating speech...", file=sys.stderr)
    print(f"   Text: {args.text[:60]}{'...' if len(args.text) > 60 else ''}", file=sys.stderr)
    print(f"   Speaker: {args.speaker} ({SPEAKERS[args.speaker]['lang']})", file=sys.stderr)
    if args.instruct:
        print(f"   Instruction: {args.instruct}", file=sys.stderr)
    
    try:
        wavs, sr = model.generate_custom_voice(
            text=args.text,
            language=args.language,
            speaker=args.speaker,
            instruct=args.instruct if args.instruct else None,
        )
        
        # Save output
        output_path = Path(args.output).expanduser().resolve()
        output_path.parent.mkdir(parents=True, exist_ok=True)
        
        sf.write(str(output_path), wavs[0], sr)
        print(f"✅ Audio saved: {output_path}", file=sys.stderr)
        
        # Print path to stdout (for OpenClaw integration)
        print(str(output_path))
        
    except Exception as e:
        print(f"❌ Error during synthesis: {e}", file=sys.stderr)
        import traceback
        traceback.print_exc(file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
```

