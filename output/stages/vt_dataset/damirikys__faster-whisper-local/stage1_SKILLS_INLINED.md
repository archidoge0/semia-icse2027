---
name: faster-whisper
description: Local speech-to-text using faster-whisper. High-performance transcription with GPU acceleration support. Includes word-level timestamps and distilled models. Use when asked to "transcribe audio", "whisper", or "speech to text".
metadata:
  {
    "openclaw":
      {
        "requires":
          {
            "bins": ["ffmpeg", "python3"],
            "pip": ["faster-whisper", "torch"],
          },
      },
  }
---

# Faster-Whisper

High-performance local speech-to-text using faster-whisper.

## Setup

### 1. Run Setup Script
Execute the setup script to create a virtual environment and install dependencies. It will automatically detect NVIDIA GPUs for CUDA acceleration.

```bash
./setup.sh
```

Requirements:
- Python 3.10 or later
- ffmpeg (installed on the system)

## Usage

Use the transcription script to process audio files.

### Basic Transcription
```bash
./scripts/transcribe audio.mp3
```

### Advanced Options
- **Specific Model**: `./scripts/transcribe audio.mp3 --model large-v3-turbo`
- **Word Timestamps**: `./scripts/transcribe audio.mp3 --word-timestamps`
- **JSON Output**: `./scripts/transcribe audio.mp3 --json`
- **VAD (Silence Removal)**: `./scripts/transcribe audio.mp3 --vad`

## Available Models

- `distil-large-v3` (default): Best balance of speed and accuracy.
- `large-v3-turbo`: Recommended for multilingual or highest accuracy tasks.
- `medium.en`, `small.en`: Faster, English-only versions.

## Troubleshooting

- **No GPU detected**: Ensure NVIDIA drivers and CUDA are correctly installed. CPU transcription is significantly slower.
- **OOM Error**: Use a smaller model (e.g., `small` or `base`) or use `--compute-type int8`.

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "damirikys",
  "slug": "faster-whisper-local",
  "displayName": "Faster Whisper Local",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771567483270,
    "commit": "https://github.com/openclaw/skills/commit/cdc0b11b6a595d7b8fcec1b6e7a1c3633c76274d"
  },
  "history": []
}
```

### requirements.txt

```text
# Core dependency — PyTorch installed separately by setup script (with CUDA if GPU detected)
faster-whisper>=1.0.0
```

### scripts/transcribe.py

```python
#!/usr/bin/env python3
"""
faster-whisper transcription CLI
High-performance speech-to-text using CTranslate2 backend
"""

import sys
import json
import argparse
from pathlib import Path

try:
    from faster_whisper import WhisperModel
except ImportError:
    print("Error: faster-whisper not installed", file=sys.stderr)
    print("Run setup: ./setup.sh", file=sys.stderr)
    sys.exit(1)


def check_cuda_available():
    """Check if CUDA is available and return device info."""
    try:
        import torch
        if torch.cuda.is_available():
            return True, torch.cuda.get_device_name(0)
        return False, None
    except ImportError:
        return False, None


def main():
    parser = argparse.ArgumentParser(
        description="Transcribe audio with faster-whisper"
    )
    parser.add_argument(
        "audio",
        metavar="AUDIO_FILE",
        help="Path to audio file (mp3, wav, m4a, flac, ogg, webm)"
    )
    parser.add_argument(
        "-m", "--model",
        default="distil-large-v3",
        metavar="NAME",
        help="Whisper model to use (default: distil-large-v3). Options: tiny, base, small, medium, large-v3, large-v3-turbo, distil-large-v3, distil-medium.en"
    )
    parser.add_argument(
        "-l", "--language",
        default=None,
        metavar="CODE",
        help="Language code, e.g. en, es, fr, zh (auto-detects if omitted)"
    )
    parser.add_argument(
        "--word-timestamps",
        action="store_true",
        help="Include word-level timestamps in output"
    )
    parser.add_argument(
        "--beam-size",
        type=int,
        default=5,
        metavar="N",
        help="Beam search size; higher = more accurate but slower (default: 5)"
    )
    parser.add_argument(
        "--vad",
        action="store_true",
        help="Enable voice activity detection to skip silence"
    )
    parser.add_argument(
        "-j", "--json",
        action="store_true",
        help="Output full transcript as JSON with segments and metadata"
    )
    parser.add_argument(
        "-o", "--output",
        metavar="FILE",
        help="Write transcript to FILE instead of stdout"
    )
    parser.add_argument(
        "--device",
        default="auto",
        choices=["auto", "cpu", "cuda"],
        help="Compute device: auto (detect GPU), cpu, or cuda (default: auto)"
    )
    parser.add_argument(
        "--compute-type",
        default="auto",
        choices=["auto", "int8", "float16", "float32"],
        help="Quantization: auto, int8 (fast CPU), float16 (GPU), float32 (default: auto)"
    )
    parser.add_argument(
        "-q", "--quiet",
        action="store_true",
        help="Suppress progress and status messages"
    )

    args = parser.parse_args()

    # Validate audio file
    audio_path = Path(args.audio)
    if not audio_path.exists():
        print(f"Error: Audio file not found: {args.audio}", file=sys.stderr)
        sys.exit(1)

    # Auto-detect device and compute type
    device = args.device
    compute_type = args.compute_type

    cuda_available, gpu_name = check_cuda_available()

    if device == "auto":
        if cuda_available:
            device = "cuda"
        else:
            device = "cpu"
            # Warn if no CUDA but not explicitly requested CPU
            if not args.quiet:
                print("⚠️  CUDA not available — using CPU (this will be slow!)", file=sys.stderr)
                print("   To enable GPU: pip install torch --index-url https://download.pytorch.org/whl/cu121", file=sys.stderr)
                print("   Or re-run: ./setup.sh", file=sys.stderr)
                print("", file=sys.stderr)

    if compute_type == "auto":
        # Optimize based on device
        if device == "cuda":
            compute_type = "float16"  # Best for GPU
        else:
            compute_type = "int8"  # Best for CPU (4x speedup)

    if not args.quiet:
        if device == "cuda" and gpu_name:
            print(f"Loading model: {args.model} ({device}, {compute_type}) on {gpu_name}", file=sys.stderr)
        else:
            print(f"Loading model: {args.model} ({device}, {compute_type})", file=sys.stderr)

    # Load model
    try:
        model = WhisperModel(
            args.model,
            device=device,
            compute_type=compute_type
        )
    except Exception as e:
        print(f"Error loading model: {e}", file=sys.stderr)
        sys.exit(1)

    # Transcribe
    try:
        if not args.quiet:
            print(f"Transcribing: {audio_path.name}", file=sys.stderr)

        segments, info = model.transcribe(
            str(audio_path),
            language=args.language,
            beam_size=args.beam_size,
            word_timestamps=args.word_timestamps,
            vad_filter=args.vad,
        )

        # Collect results
        result = {
            "text": "",
            "language": info.language,
            "language_probability": info.language_probability,
            "duration": info.duration,
            "segments": []
        }

        for segment in segments:
            result["text"] += segment.text

            segment_data = {
                "start": segment.start,
                "end": segment.end,
                "text": segment.text,
            }

            if args.word_timestamps and segment.words:
                segment_data["words"] = [
                    {
                        "word": word.word,
                        "start": word.start,
                        "end": word.end,
                        "probability": word.probability,
                    }
                    for word in segment.words
                ]

            result["segments"].append(segment_data)

        # Output
        if args.json:
            output = json.dumps(result, indent=2, ensure_ascii=False)
        else:
            output = result["text"].strip()

        if args.output:
            Path(args.output).write_text(output, encoding="utf-8")
            if not args.quiet:
                print(f"Saved to: {args.output}", file=sys.stderr)
        else:
            print(output)

    except Exception as e:
        print(f"Error during transcription: {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
```

### setup.sh

```shell
#!/usr/bin/env bash
# faster-whisper skill setup
# Creates venv and installs dependencies (with GPU support where available)

set -e

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
VENV_DIR="$SCRIPT_DIR/.venv"

echo "🎙️ Setting up faster-whisper skill..."

# Detect OS
OS="$(uname -s)"
ARCH="$(uname -m)"

case "$OS" in
    Linux*)  OS_TYPE="linux" ;;
    Darwin*) OS_TYPE="macos" ;;
    *)       OS_TYPE="unknown" ;;
esac

echo "✓ Platform: $OS_TYPE ($ARCH)"

# Check for Python 3.10+
if ! command -v python3 &> /dev/null; then
    echo "❌ Python 3 not found. Please install Python 3.10 or later."
    exit 1
fi

PYTHON_VERSION=$(python3 -c 'import sys; print(f"{sys.version_info.major}.{sys.version_info.minor}")')
PYTHON_MAJOR=$(echo "$PYTHON_VERSION" | cut -d. -f1)
PYTHON_MINOR=$(echo "$PYTHON_VERSION" | cut -d. -f2)

if [ "$PYTHON_MAJOR" -lt 3 ] || ([ "$PYTHON_MAJOR" -eq 3 ] && [ "$PYTHON_MINOR" -lt 10 ]); then
    echo "❌ Python 3.10+ required (found $PYTHON_VERSION)"
    exit 1
fi

echo "✓ Python $PYTHON_VERSION"

# Check for ffmpeg (required)
if ! command -v ffmpeg &> /dev/null; then
    echo "❌ ffmpeg not found (required for audio processing)"
    echo ""
    echo "Install ffmpeg:"
    if [ "$OS_TYPE" = "macos" ]; then
        echo "   brew install ffmpeg"
    else
        echo "   Ubuntu/Debian: sudo apt install ffmpeg"
        echo "   Fedora: sudo dnf install ffmpeg"
        echo "   Arch: sudo pacman -S ffmpeg"
    fi
    echo ""
    exit 1
fi

echo "✓ ffmpeg found"

# Detect GPU/acceleration availability
HAS_CUDA=false
HAS_APPLE_SILICON=false
GPU_NAME=""
NVIDIA_SMI=""

if [ "$OS_TYPE" = "linux" ]; then
    # Check for NVIDIA GPU (Linux/WSL)
    # Try nvidia-smi in PATH first
    if command -v nvidia-smi &> /dev/null; then
        NVIDIA_SMI="nvidia-smi"
    else
        # WSL2: nvidia-smi is in /usr/lib/wsl/lib/ (not in PATH by default)
        # Check if we're in WSL2 and look for nvidia-smi there
        if grep -qi microsoft /proc/version 2>/dev/null; then
            # We're in WSL2 - search for nvidia-smi in WSL lib directories
            for wsl_smi in /usr/lib/wsl/lib/nvidia-smi /usr/lib/wsl/drivers/*/nvidia-smi; do
                if [ -f "$wsl_smi" ]; then
                    NVIDIA_SMI="$wsl_smi"
                    echo "✓ WSL2 detected"
                    break
                fi
            done
        fi
    fi
    
    # If we found nvidia-smi, get GPU info
    if [ -n "$NVIDIA_SMI" ]; then
        GPU_NAME=$($NVIDIA_SMI --query-gpu=name --format=csv,noheader 2>/dev/null | head -1)
        if [ -n "$GPU_NAME" ]; then
            HAS_CUDA=true
        fi
    fi
elif [ "$OS_TYPE" = "macos" ]; then
    # Check for Apple Silicon
    if [ "$ARCH" = "arm64" ]; then
        HAS_APPLE_SILICON=true
        GPU_NAME="Apple Silicon"
        echo "✓ Apple Silicon detected"
    fi
fi

if [ "$HAS_CUDA" = true ]; then
    echo "✓ GPU detected: $GPU_NAME"
fi

# Create venv
if [ -d "$VENV_DIR" ]; then
    echo "✓ Virtual environment exists"
else
    echo "Creating virtual environment..."
    if command -v uv &> /dev/null; then
        uv venv "$VENV_DIR" --python python3
    else
        python3 -m venv "$VENV_DIR"
    fi
    echo "✓ Virtual environment created"
fi

# Install dependencies
echo "Installing faster-whisper..."
if command -v uv &> /dev/null; then
    uv pip install --python "$VENV_DIR/bin/python" -r "$SCRIPT_DIR/requirements.txt"
else
    "$VENV_DIR/bin/pip" install --upgrade pip
    "$VENV_DIR/bin/pip" install -r "$SCRIPT_DIR/requirements.txt"
fi

# Install PyTorch based on platform
if [ "$HAS_CUDA" = true ]; then
    echo ""
    echo "🚀 Installing PyTorch with CUDA support..."
    echo "   This enables ~10-20x faster transcription on your GPU."
    echo ""
    if command -v uv &> /dev/null; then
        uv pip install --python "$VENV_DIR/bin/python" torch --index-url https://download.pytorch.org/whl/cu121
    else
        "$VENV_DIR/bin/pip" install torch --index-url https://download.pytorch.org/whl/cu121
    fi
    echo "✓ PyTorch with CUDA installed"
elif [ "$OS_TYPE" = "macos" ]; then
    echo ""
    echo "🍎 Installing PyTorch for macOS..."
    if command -v uv &> /dev/null; then
        uv pip install --python "$VENV_DIR/bin/python" torch
    else
        "$VENV_DIR/bin/pip" install torch
    fi
    echo "✓ PyTorch installed"
    if [ "$HAS_APPLE_SILICON" = true ]; then
        echo "ℹ️  Note: faster-whisper uses CPU on macOS (Apple Silicon is still fast!)"
    fi
else
    echo ""
    echo "ℹ️  No NVIDIA GPU detected. Using CPU mode."
    echo "   If you have a GPU, ensure CUDA drivers are installed."
fi

# Make scripts executable
chmod +x "$SCRIPT_DIR/scripts/"*

echo ""
echo "✅ Setup complete!"
echo ""
if [ "$HAS_CUDA" = true ]; then
    echo "🚀 GPU acceleration enabled — expect ~20x realtime speed"
elif [ "$HAS_APPLE_SILICON" = true ]; then
    echo "🍎 Apple Silicon — expect ~3-5x realtime speed on CPU"
else
    echo "💻 CPU mode — transcription will be slower but functional"
fi
echo ""
echo "Usage:"
echo "  $SCRIPT_DIR/scripts/transcribe audio.mp3"
echo ""
echo "First run will download the model (~756MB for distil-large-v3)."
```

