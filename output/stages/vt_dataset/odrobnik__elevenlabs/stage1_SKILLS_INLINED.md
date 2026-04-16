---
name: elevenlabs
description: Text-to-speech, sound effects, music generation, voice management, and quota checks via the ElevenLabs API. Use when generating audio with ElevenLabs or managing voices.
version: 1.3.3
homepage: https://github.com/odrobnik/elevenlabs-skill
metadata:
  {
    "openclaw":
      {
        "emoji": "🔊",
        "requires": { "bins": ["python3", "ffmpeg", "afplay"], "python": ["requests"], "env": ["ELEVENLABS_API_KEY"] },
        "primaryEnv": "ELEVENLABS_API_KEY",
      },
  }
---

# ElevenLabs Skill

Core tools for interacting with the ElevenLabs API for sound generation, music, and voice management.

## Setup

See [SETUP.md](SETUP.md) for prerequisites and setup instructions.

## Models

| Model | ID | Use Case |
|-------|----|----------|
| **Eleven v3** | `eleven_v3` | ⭐ Best for expressive/creative audio. Supports **audio tags** (square brackets): `[laughs]`, `[sighs]`, `[whispers]`, `[excited]`, `[grumpy voice]`, `[clears throat]`, etc. Use for storytelling, characters, demos. |
| Multilingual v2 | `eleven_multilingual_v2` | Stable multilingual. No audio tags. Good for straightforward narration. |
| Turbo v2.5 | `eleven_turbo_v2_5` | Low-latency, good for non-English (German TTS). Required for realtime/conversational. |
| Flash v2.5 | `eleven_flash_v2_5` | Fastest, lowest cost. |

### v3 Audio Tags (square brackets, NOT XML/SSML)
```
[laughs], [chuckles], [sighs], [clears throat], [whispers], [shouts]
[excited], [sad], [angry], [warmly], [deadpan], [sarcastic]
[grumpy voice], [philosophical], [whiny voice], [resigned]
[laughs hard], [sighs deeply], [pause]
```
Tags can be placed anywhere in text. Combine freely. v3 understands emotional context deeply.

## Output Formats

All scripts support multiple output formats via `--format`:

| Format | Description |
|--------|-------------|
| `mp3_44100_128` | MP3, 44.1kHz, 128kbps (default) |
| `mp3_44100_192` | MP3, 44.1kHz, 192kbps |
| `mp3_44100_96` | MP3, 44.1kHz, 96kbps |
| `mp3_44100_64` | MP3, 44.1kHz, 64kbps |
| `mp3_44100_32` | MP3, 44.1kHz, 32kbps |
| `mp3_24000_48` | MP3, 24kHz, 48kbps |
| `mp3_22050_32` | MP3, 22.05kHz, 32kbps |
| `opus_48000_192` | Opus, 48kHz, 192kbps ⭐ best for AirPlay |
| `opus_48000_128` | Opus, 48kHz, 128kbps |
| `opus_48000_96` | Opus, 48kHz, 96kbps |
| `opus_48000_64` | Opus, 48kHz, 64kbps |
| `opus_48000_32` | Opus, 48kHz, 32kbps |
| `pcm_16000` | Raw PCM, 16kHz |
| `pcm_22050` | Raw PCM, 22.05kHz |
| `pcm_24000` | Raw PCM, 24kHz |
| `alaw_8000` | A-law, 8kHz (telephony) |

## Tools

### 1. Speech (`speech.py`)
Text-to-speech using ElevenLabs voices.

```bash
# Basic usage
python3 {baseDir}/scripts/speech.py "Hello world" -v <voice_id> -o output.mp3

# With format option
python3 {baseDir}/scripts/speech.py "Hello world" -v <voice_id> -o output.pcm --format pcm_44100

# With voice settings
python3 {baseDir}/scripts/speech.py "Hello" -v <voice_id> -o out.mp3 --stability 0.7 --similarity 0.8
```

### 2. Sound Effects (`sfx.py`)
Generate sound effects and short audio clips.

```bash
# Generate a sound
python3 {baseDir}/scripts/sfx.py "Cinematic boom" -o boom.mp3

# Generate a loop
python3 {baseDir}/scripts/sfx.py "Lo-fi hip hop beat" --duration 10 --loop -o beat.mp3

# Different format
python3 {baseDir}/scripts/sfx.py "Whoosh" -o whoosh.pcm --format pcm_44100
```

### 3. Music Generation (`music.py`)
Generate full musical compositions or instrumental tracks.

```bash
# Generate instrumental intro
python3 {baseDir}/scripts/music.py --prompt "Upbeat 6s news intro sting, instrumental" --length-ms 6000 -o intro.mp3

# Generate background bed
python3 {baseDir}/scripts/music.py --prompt "Soft ambient synth pad" --length-ms 30000 -o bed.mp3

# High quality MP3
python3 {baseDir}/scripts/music.py --prompt "Jazz piano" --length-ms 10000 -o jazz.mp3 --output-format mp3_44100_192
```

### 4. Voices (`voices.py`)
List available voices and their IDs.

```bash
# List voices
python3 {baseDir}/scripts/voices.py

# JSON output
python3 {baseDir}/scripts/voices.py --json
```

### 5. Voice Cloning (`voiceclone.py`)
Create instant voice clones from audio samples.

**Security:** by default this script will only read files from:
- `~/.openclaw/elevenlabs/voiceclone-samples/`

Copy your samples there (or pass `--sample-dir`). Reading files outside the sample directory is blocked.

```bash
# Clone from audio files (put samples into ~/.openclaw/elevenlabs/voiceclone-samples)
python3 {baseDir}/scripts/voiceclone.py --name "MyVoice" --files sample1.mp3 sample2.mp3

# Use a custom sample dir
python3 {baseDir}/scripts/voiceclone.py --name "Andi" --sample-dir ./samples --files a.m4a b.m4a --language de --gender male

# With description and noise removal
python3 {baseDir}/scripts/voiceclone.py --name "Andi" --files a.m4a b.m4a --description "German male" --denoise
```

### 6. Quota & Usage (`quota.py`)
Check subscription quota and usage statistics.

```bash
# Show current quota
python3 {baseDir}/scripts/quota.py

# Include usage breakdown by voice
python3 {baseDir}/scripts/quota.py --usage

# Last 7 days usage
python3 {baseDir}/scripts/quota.py --usage --days 7

# JSON output
python3 {baseDir}/scripts/quota.py --json
```

Output:
```
📊 ElevenLabs Quota
=======================================
Plan:      pro (active) — annual
Characters: 66.6K / 500.0K (13.3%)
           [███░░░░░░░░░░░░░░░░░░░░░░░░░░░]
Resets:    2026-02-18 (29 days)
Voices:    22 / 160 (IVC: ✓)
Pro Voice: 0 / 1 (PVC: ✓)
```

## [Additional Markdown]

### SETUP.md

# ElevenLabs - Setup Instructions

## Prerequisites

### Required Software

- **Python 3** — For running the ElevenLabs API scripts
- **ffmpeg** — For audio format conversion (used by some helper scripts)
  ```bash
  brew install ffmpeg
  ```
- **afplay** (macOS) — For optional audio playback (built-in on macOS)

Requires the `requests` Python package:

```bash
python3 -m pip install requests
```

### API Key

You need an ElevenLabs API key:

1. Sign up at: https://elevenlabs.io
2. Get your API key from the dashboard
3. Set environment variable:
   ```bash
   export ELEVENLABS_API_KEY="your-api-key-here"
   ```

Add to your shell profile (`.zshrc`, `.bashrc`, etc.) for persistence.

## Configuration

### API Key Location

The skill looks for `ELEVENLABS_API_KEY` in:
1. Environment variables (recommended)
2. `.env` file in skill folder (optional)
3. `.env` in dedicated state dir (see below)

### State Directory

Some scripts (like `quota.py`) use a dedicated state directory:
- **Default**: `~/.openclaw/elevenlabs/`
- **Override**: Set `ELEVENLABS_DIR` environment variable

The state directory can contain:
- `.env` file with `ELEVENLABS_API_KEY`
- Cached quota/usage data
- Voice clone samples (in `voiceclone-samples/`)

Created automatically on first use.

### Voice Cloning Samples

For security, `voiceclone.py` only reads audio files from:
- `~/.openclaw/elevenlabs/voiceclone-samples/`

Copy your voice samples there before running voice clone commands:
```bash
mkdir -p ~/.openclaw/elevenlabs/voiceclone-samples
cp ~/path/to/sample.mp3 ~/.openclaw/elevenlabs/voiceclone-samples/
```

Or use `--sample-dir <path>` to specify a different directory.

## Output Formats

All scripts support multiple audio formats via `--format`:

### Recommended Formats
- **`opus_48000_192`** — Best for AirPlay announcements (high quality, efficient)
- **`mp3_44100_192`** — High-quality MP3 for general use
- **`mp3_44100_128`** — Default (good quality, smaller files)

### Low-latency Formats
- **`pcm_16000`** — Raw PCM for real-time applications
- **`pcm_24000`** — Higher quality PCM

### Telephony
- **`alaw_8000`** — A-law encoding for phone systems

See SKILL.md for full format list.

## Models

Different models for different use cases:

| Model | Use When |
|-------|----------|
| **eleven_v3** | ⭐ Default - Supports audio tags like `[laughs]`, `[sighs]`, best for storytelling |
| **eleven_turbo_v2_5** | Low-latency, required for real-time/conversational, good for German |
| **eleven_flash_v2_5** | Fastest/cheapest for simple narration |

## Verification

Test your setup:

```bash
# Check quota
python3 ~/Developer/Skills/elevenlabs/scripts/quota.py

# List voices
python3 ~/Developer/Skills/elevenlabs/scripts/voices.py

# Generate test audio
python3 ~/Developer/Skills/elevenlabs/scripts/speech.py "Hello world" \
  -v <voice-id> -o test.mp3
```

Get a voice ID from the voices list, then generate speech to verify everything works.


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "odrobnik",
  "slug": "elevenlabs",
  "displayName": "Elevenlabs",
  "latest": {
    "version": "1.3.3",
    "publishedAt": 1770988106873,
    "commit": "https://github.com/openclaw/skills/commit/f1aeb35f0f13b961432c250f1c6c51dd2398ea91"
  },
  "history": [
    {
      "version": "1.3.2",
      "publishedAt": 1770974347215,
      "commit": "https://github.com/openclaw/skills/commit/5e0c694073518930343fea39e671c580a9716d22"
    },
    {
      "version": "1.2.2",
      "publishedAt": 1770881513195,
      "commit": "https://github.com/openclaw/skills/commit/93036629411f7c6b5614b6ad726c6d7c2a7e6533"
    },
    {
      "version": "1.2.1",
      "publishedAt": 1770874435061,
      "commit": "https://github.com/openclaw/skills/commit/5583838b7585821843b4757d02c9a63f562205fc"
    },
    {
      "version": "1.1.3",
      "publishedAt": 1770841448847,
      "commit": "https://github.com/openclaw/skills/commit/c36d0c7bc6e82f8c3ecea72a9ab77f995c72e5cb"
    },
    {
      "version": "1.1.0",
      "publishedAt": 1770146873432,
      "commit": "https://github.com/clawdbot/skills/commit/5ab7fc36e7d3ef28e1bbdd961345bbee04120bc7"
    }
  ]
}
```

### scripts/_pathguard.py

```python
"""Output path sanitisation for ElevenLabs scripts.

Ensures output files stay within the workspace root or /tmp.
"""

import os
from pathlib import Path


def _find_workspace_root() -> Path:
    """Walk up from CWD to find workspace root."""
    cwd = Path.cwd()
    if (cwd / "skills").is_dir():
        return cwd

    d = Path(__file__).resolve().parent
    for _ in range(6):
        if (d / "skills").is_dir() and d != d.parent:
            return d
        d = d.parent
    return cwd


_ALLOWED_ROOTS: list[Path] | None = None


def _get_allowed_roots() -> list[Path]:
    global _ALLOWED_ROOTS
    if _ALLOWED_ROOTS is None:
        _ALLOWED_ROOTS = [
            _find_workspace_root(),
            Path("/tmp").resolve(),
            Path(os.environ.get("TMPDIR", "/tmp")).resolve(),
        ]
    return _ALLOWED_ROOTS


def safe_output_path(raw: str) -> Path:
    """Resolve an output path and verify it's under an allowed root.

    Allowed roots: workspace directory, /tmp, $TMPDIR.
    Raises ValueError if the resolved path escapes all allowed roots.
    """
    p = Path(raw).expanduser().resolve()
    for root in _get_allowed_roots():
        try:
            if p == root or p.is_relative_to(root):
                return p
        except AttributeError:
            # Python < 3.9
            if str(p).startswith(str(root) + "/") or p == root:
                return p

    roots_str = ", ".join(str(r) for r in _get_allowed_roots())
    raise ValueError(
        f"Output path '{raw}' resolves to '{p}' which is outside allowed directories: {roots_str}"
    )
```

### scripts/dialogs.py

```python
#!/usr/bin/env python3
"""
ElevenLabs Text-to-Dialogue API wrapper.

Generates multi-speaker dialogue with timestamps and optional per-speaker track splitting.

Usage (CLI):
    # Generate combined audio + JSON metadata
    python3 dialogs.py script.json -o output.mp3
    
    # Split into per-speaker tracks
    python3 dialogs.py script.json -o output.mp3 --split-speakers
    
    # Input JSON format:
    # [
    #   {"text": "Hello!", "voice_id": "voice1"},
    #   {"text": "Hi there!", "voice_id": "voice2"}
    # ]

Usage (Module):
    from dialogs import generate_dialogue
    result = generate_dialogue(inputs=[...])
    # result.audio_bytes, result.voice_segments, result.alignment
"""

import argparse
import json
import os
import subprocess
import sys
from dataclasses import dataclass
from pathlib import Path
from typing import Any

import requests


DEFAULT_MODEL = "eleven_v3"
API_URL = "https://api.elevenlabs.io/v1/text-to-dialogue"

# Supported output formats
OUTPUT_FORMATS = [
    "mp3_44100_128",
    "mp3_44100_192", 
    "mp3_22050_32",
    "pcm_16000",
    "pcm_22050",
    "pcm_24000",
    "pcm_44100",
    "ulaw_8000",
]
DEFAULT_OUTPUT_FORMAT = "mp3_44100_128"


@dataclass
class VoiceSegment:
    voice_id: str
    start_time_seconds: float
    end_time_seconds: float
    character_start_index: int
    character_end_index: int
    dialogue_input_index: int


@dataclass
class DialogueResult:
    audio_bytes: bytes
    voice_segments: list[VoiceSegment]
    alignment: dict[str, Any] | None
    normalized_alignment: dict[str, Any] | None
    character_cost: int | None = None


def generate_dialogue(
    inputs: list[dict[str, str]],
    api_key: str | None = None,
    model_id: str = DEFAULT_MODEL,
    output_format: str = DEFAULT_OUTPUT_FORMAT,
    stability: float | None = None,
    language_code: str | None = None,
    seed: int | None = None,
    apply_text_normalization: str = "auto",
) -> DialogueResult:
    """
    Generate dialogue audio from a list of text/voice_id pairs.
    
    Args:
        inputs: List of {"text": str, "voice_id": str} dicts
        api_key: ElevenLabs API key (or use ELEVENLABS_API_KEY env var)
        model_id: Model to use (default: eleven_v3)
        output_format: Audio format (default: mp3_44100_128)
        stability: Voice stability (0-1)
        language_code: ISO 639-1 language code
        seed: Deterministic seed (0-4294967295)
        apply_text_normalization: "auto", "on", or "off"
    
    Returns:
        DialogueResult with audio_bytes, voice_segments, and alignment info
    """
    api_key = api_key or os.environ.get("ELEVENLABS_API_KEY")
    if not api_key:
        raise ValueError("ELEVENLABS_API_KEY not set")
    
    # Build request
    url = f"{API_URL}?output_format={output_format}"
    
    headers = {
        "xi-api-key": api_key,
        "Content-Type": "application/json",
    }
    
    data: dict[str, Any] = {
        "inputs": inputs,
        "model_id": model_id,
        "apply_text_normalization": apply_text_normalization,
    }
    
    if stability is not None:
        data["settings"] = {"stability": stability}
    
    if language_code:
        data["language_code"] = language_code
    
    if seed is not None:
        data["seed"] = seed
    
    # Make request
    response = requests.post(url, headers=headers, json=data, timeout=300)
    
    if response.status_code != 200:
        detail = response.text
        try:
            detail = response.json().get("detail", detail)
        except Exception:
            pass
        raise RuntimeError(f"ElevenLabs API error {response.status_code}: {detail}")
    
    # Extract character cost from response headers
    char_cost = response.headers.get("character-cost")
    character_cost = int(char_cost) if char_cost else None

    # Endpoint returns raw audio bytes (no timestamps)
    audio_bytes = response.content

    return DialogueResult(
        audio_bytes=audio_bytes,
        voice_segments=[],
        alignment=None,
        normalized_alignment=None,
        character_cost=character_cost,
    )


def split_by_speakers(
    audio_path: Path,
    voice_segments: list[VoiceSegment],
    output_dir: Path,
) -> dict[str, list[Path]]:
    """
    Split combined audio into per-speaker clips using ffmpeg.
    
    Returns dict mapping voice_id -> list of clip paths.
    """
    output_dir.mkdir(parents=True, exist_ok=True)
    
    speaker_clips: dict[str, list[Path]] = {}
    
    for i, seg in enumerate(voice_segments):
        voice_id = seg.voice_id
        if voice_id not in speaker_clips:
            speaker_clips[voice_id] = []
        
        clip_path = output_dir / f"clip_{i:03d}_{voice_id[:8]}.mp3"
        
        # Extract segment with ffmpeg
        cmd = [
            "ffmpeg", "-y",
            "-i", str(audio_path),
            "-ss", str(seg.start_time_seconds),
            "-to", str(seg.end_time_seconds),
            "-c", "copy",
            str(clip_path),
        ]
        
        result = subprocess.run(cmd, capture_output=True, text=True)
        if result.returncode != 0:
            print(f"Warning: ffmpeg failed for segment {i}: {result.stderr}", file=sys.stderr)
            continue
        
        speaker_clips[voice_id].append(clip_path)
    
    return speaker_clips


def main():
    parser = argparse.ArgumentParser(
        description="Generate multi-speaker dialogue using ElevenLabs API",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Input JSON format:
  [
    {"text": "Hello, how are you?", "voice_id": "voice_id_1"},
    {"text": "I'm doing great!", "voice_id": "voice_id_2"}
  ]

Examples:
  %(prog)s inputs.json -o dialogue.mp3
  %(prog)s inputs.json -o dialogue.mp3 --split-speakers --split-dir clips/
  %(prog)s inputs.json -o dialogue.mp3 --format pcm_44100 --model eleven_v3
""",
    )
    parser.add_argument("input", help="JSON file with dialogue inputs")
    parser.add_argument("-o", "--output", required=True, help="Output audio file")
    parser.add_argument(
        "--format",
        default=DEFAULT_OUTPUT_FORMAT,
        choices=OUTPUT_FORMATS,
        help=f"Output format (default: {DEFAULT_OUTPUT_FORMAT})",
    )
    parser.add_argument("--model", default=DEFAULT_MODEL, help=f"Model ID (default: {DEFAULT_MODEL})")
    parser.add_argument("--stability", type=float, help="Voice stability (0-1)")
    parser.add_argument("--language", help="Language code (ISO 639-1)")
    parser.add_argument("--seed", type=int, help="Deterministic seed")
    parser.add_argument(
        "--normalize",
        choices=["auto", "on", "off"],
        default="auto",
        help="Text normalization mode",
    )
    parser.add_argument(
        "--split-speakers",
        action="store_true",
        help="Split output into per-speaker clips",
    )
    parser.add_argument(
        "--split-dir",
        help="Directory for split clips (default: <output>_clips/)",
    )
    parser.add_argument(
        "--metadata",
        help="Output JSON file for voice_segments and alignment data",
    )

    args = parser.parse_args()

    # Load inputs
    input_path = Path(args.input)
    if not input_path.exists():
        print(f"Error: Input file not found: {input_path}", file=sys.stderr)
        sys.exit(1)
    
    with open(input_path) as f:
        inputs = json.load(f)
    
    if not isinstance(inputs, list):
        print("Error: Input JSON must be a list of {text, voice_id} objects", file=sys.stderr)
        sys.exit(1)

    try:
        print(f"Generating dialogue with {len(inputs)} lines...", file=sys.stderr)
        
        result = generate_dialogue(
            inputs=inputs,
            model_id=args.model,
            output_format=args.format,
            stability=args.stability,
            language_code=args.language,
            seed=args.seed,
            apply_text_normalization=args.normalize,
        )
        
        # Write combined audio (path-guarded)
        from _pathguard import safe_output_path
        output_path = safe_output_path(args.output)
        output_path.parent.mkdir(parents=True, exist_ok=True)
        with open(output_path, "wb") as f:
            f.write(result.audio_bytes)
        print(f"Generated: {output_path}", file=sys.stderr)
        
        # Write metadata if requested
        # Note: we intentionally omit `audio_base64` to keep the file small.
        if args.metadata:
            metadata = {
                "model_id": args.model,
                "output_format": args.format,
                "normalize": args.normalize,
                "inputs": inputs,
                "voice_segments": [
                    {
                        "voice_id": seg.voice_id,
                        "start_time_seconds": seg.start_time_seconds,
                        "end_time_seconds": seg.end_time_seconds,
                        "character_start_index": seg.character_start_index,
                        "character_end_index": seg.character_end_index,
                        "dialogue_input_index": seg.dialogue_input_index,
                    }
                    for seg in result.voice_segments
                ],
                "alignment": result.alignment,
                "normalized_alignment": result.normalized_alignment,
            }
            meta_path = safe_output_path(args.metadata)
            meta_path.parent.mkdir(parents=True, exist_ok=True)
            with open(meta_path, "w") as f:
                json.dump(metadata, f, indent=2)
            print(f"Metadata: {meta_path}", file=sys.stderr)
        
        # Split by speakers if requested
        if args.split_speakers:
            if args.split_dir:
                split_dir = safe_output_path(args.split_dir)
            else:
                split_dir = Path(str(output_path).replace(output_path.suffix, "_clips"))
            
            print(f"Splitting into per-speaker clips...", file=sys.stderr)
            speaker_clips = split_by_speakers(output_path, result.voice_segments, split_dir)
            
            for voice_id, clips in speaker_clips.items():
                print(f"  {voice_id[:8]}...: {len(clips)} clips", file=sys.stderr)
        
        # Print summary
        total_duration = max(seg.end_time_seconds for seg in result.voice_segments) if result.voice_segments else 0
        print(f"Duration: {total_duration:.2f}s, Segments: {len(result.voice_segments)}", file=sys.stderr)
        if result.character_cost is not None:
            print(f"character_cost={result.character_cost}")

    except Exception as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
```

### scripts/music.py

```python
#!/usr/bin/env python3
"""Generate a music clip via ElevenLabs Music API.

This is a small helper for ClawdCast Studio so we can generate intro/outro stings
(or background beds) on the fly, then feed them into `music.py`.

Examples:
  python musicgen.py \
    --prompt "Upbeat 6s news intro sting, instrumental" \
    --length-ms 6000 \
    -o intro.mp3

  python musicgen.py \
    --prompt "Soft 8s outro sting, warm synth pad" \
    --length-ms 8000 \
    -o outro.mp3

API docs:
  https://elevenlabs.io/docs/api-reference/music/compose
"""

from __future__ import annotations

import argparse
import os
import sys
from pathlib import Path

import requests


def compose_music(
    *,
    api_key: str,
    prompt: str | None,
    composition_plan_json: str | None,
    length_ms: int | None,
    model_id: str,
    force_instrumental: bool,
    output_format: str | None,
) -> bytes:
    url = "https://api.elevenlabs.io/v1/music"

    headers = {
        "xi-api-key": api_key,
        "Content-Type": "application/json",
        "Accept": "*/*",
    }

    params = {}
    if output_format:
        params["output_format"] = output_format

    payload: dict[str, object] = {
        "model_id": model_id,
        "force_instrumental": force_instrumental,
    }

    if prompt:
        payload["prompt"] = prompt
        if length_ms is not None:
            payload["music_length_ms"] = length_ms
    elif composition_plan_json:
        # Composition plan is expected to be a JSON string.
        # We keep it flexible so callers can pass it inline or read from file.
        import json

        payload["composition_plan"] = json.loads(composition_plan_json)
    else:
        raise ValueError("Either prompt or composition_plan_json must be provided")

    response = requests.post(url, headers=headers, params=params, json=payload, timeout=120)

    if response.status_code >= 400:
        detail = response.text.strip()
        raise RuntimeError(f"ElevenLabs music API error: {response.status_code} {detail}")

    return response.content


def main() -> int:
    parser = argparse.ArgumentParser(description="Generate a music clip via ElevenLabs")

    input_group = parser.add_mutually_exclusive_group(required=True)
    input_group.add_argument("--prompt", help="Text prompt for music generation")
    input_group.add_argument(
        "--composition-plan",
        help="Path to JSON file containing a composition_plan object",
    )

    parser.add_argument(
        "--length-ms",
        type=int,
        default=None,
        help="Music duration in ms (3000-600000). Only used with --prompt.",
    )

    parser.add_argument(
        "--model-id",
        default="music_v1",
        help="ElevenLabs music model id (default: music_v1)",
    )

    parser.add_argument(
        "--instrumental",
        dest="force_instrumental",
        action="store_true",
        default=True,
        help="Force instrumental (default: true)",
    )

    parser.add_argument(
        "--allow-vocals",
        dest="force_instrumental",
        action="store_false",
        help="Allow vocals (sets force_instrumental=false)",
    )

    parser.add_argument(
        "--output-format",
        default="mp3_22050_32",
        help=(
            "ElevenLabs output format (default: mp3_22050_32). "
            "Examples: mp3_22050_32, mp3_44100_128"
        ),
    )

    parser.add_argument(
        "-o",
        "--out",
        required=True,
        help="Output audio file path (e.g. intro.mp3)",
    )

    args = parser.parse_args()

    api_key = os.environ.get("ELEVENLABS_API_KEY")
    if not api_key:
        print("Error: ELEVENLABS_API_KEY not set", file=sys.stderr)
        return 2

    composition_plan_json = None
    if args.composition_plan:
        composition_plan_json = Path(args.composition_plan).read_text(encoding="utf-8")

    if args.length_ms is not None and args.prompt:
        if args.length_ms < 3000 or args.length_ms > 600000:
            print("Error: --length-ms must be between 3000 and 600000", file=sys.stderr)
            return 2

    try:
        audio = compose_music(
            api_key=api_key,
            prompt=args.prompt,
            composition_plan_json=composition_plan_json,
            length_ms=args.length_ms,
            model_id=args.model_id,
            force_instrumental=args.force_instrumental,
            output_format=args.output_format,
        )
    except Exception as e:
        print(f"Error: {e}", file=sys.stderr)
        return 1

    from _pathguard import safe_output_path
    out_path = safe_output_path(args.out)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_bytes(audio)

    print(f"Wrote {len(audio)} bytes -> {out_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
```

### scripts/quota.py

```python
#!/usr/bin/env python3
"""
ElevenLabs Quota & Usage API wrapper.

Usage (CLI):
    python3 quota.py                    # Show current subscription quota
    python3 quota.py --usage            # Include usage stats
    python3 quota.py --usage --days 7   # Usage stats for last 7 days
    python3 quota.py --json             # Output raw JSON

Usage (Module):
    from quota import get_subscription, get_usage_stats
    sub = get_subscription()
    print(f"Used {sub['character_count']} of {sub['character_limit']}")
"""

import argparse
import os
import sys
from datetime import datetime, timedelta
from pathlib import Path

import requests


def _find_workspace_root() -> Path:
    """Walk up from script location to find workspace root (parent of 'skills/')."""
    # Prefer CWD if it looks like a workspace (handles symlinks correctly)
    cwd = Path.cwd()
    if (cwd / "skills").is_dir():
        return cwd

    d = Path(__file__).resolve().parent
    for _ in range(6):
        if (d / "skills").is_dir() and d != d.parent:
            return d
        d = d.parent
    return Path.cwd()


def _find_state_dir() -> Path:
    """Resolve a dedicated state/config dir for this skill.

    Auth: set ELEVENLABS_API_KEY in the environment, or put it in
    workspace/elevenlabs/config.json (key: "api_key").
    """
    env = os.environ.get("ELEVENLABS_DIR")
    if env:
        return Path(env).expanduser()

    workspace = _find_workspace_root()
    ws_dir = workspace / "elevenlabs"
    if ws_dir.is_dir():
        return ws_dir

    home = Path.home()
    new = home / ".openclaw" / "elevenlabs"
    legacy = home / ".moltbot" / "elevenlabs"
    if new.is_dir() or not legacy.is_dir():
        return new
    return legacy


def get_subscription(api_key: str | None = None) -> dict:
    """
    Get subscription info including quota limits and usage.
    
    Returns dict with:
        - character_count: characters used this period
        - character_limit: total quota for billing period
        - next_character_count_reset_unix: timestamp of next reset
        - voice_limit: max voice slots
        - professional_voice_limit: max professional voices
        - can_extend_character_limit: bool
        - allowed_to_extend_character_limit: bool
        - etc.
    """
    api_key = api_key or os.environ.get("ELEVENLABS_API_KEY")
    if not api_key:
        raise ValueError("ELEVENLABS_API_KEY not set")

    url = "https://api.elevenlabs.io/v1/user/subscription"
    headers = {"xi-api-key": api_key}
    
    response = requests.get(url, headers=headers)
    if response.status_code != 200:
        raise RuntimeError(f"API error {response.status_code}: {response.text}")
    
    return response.json()


def get_usage_stats(
    api_key: str | None = None,
    start_unix_ms: int | None = None,
    end_unix_ms: int | None = None,
    breakdown_type: str = "voice",
    aggregation_interval: str = "day",
) -> dict:
    """
    Get character usage statistics over time.
    
    Args:
        start_unix_ms: Start timestamp in milliseconds (default: 30 days ago)
        end_unix_ms: End timestamp in milliseconds (default: now)
        breakdown_type: How to break down usage ("voice", "user", "api_key", "product")
        aggregation_interval: Time grouping ("hour", "day", "week", "month", "cumulative")
    
    Returns dict with:
        - time: list of unix timestamps (ms)
        - usage: map of breakdown keys to usage values per time interval
    """
    api_key = api_key or os.environ.get("ELEVENLABS_API_KEY")
    if not api_key:
        raise ValueError("ELEVENLABS_API_KEY not set")

    # Default to last 30 days — timestamps in MILLISECONDS
    if end_unix_ms is None:
        end_unix_ms = int(datetime.now().timestamp() * 1000)
    if start_unix_ms is None:
        start_unix_ms = int((datetime.now() - timedelta(days=30)).timestamp() * 1000)

    url = "https://api.elevenlabs.io/v1/usage/character-stats"
    headers = {"xi-api-key": api_key}
    params = {
        "start_unix": start_unix_ms,
        "end_unix": end_unix_ms,
        "breakdown_type": breakdown_type,
        "aggregation_interval": aggregation_interval,
    }
    
    response = requests.get(url, headers=headers, params=params)
    if response.status_code != 200:
        raise RuntimeError(f"API error {response.status_code}: {response.text}")
    
    return response.json()


def format_characters(count: int) -> str:
    """Format character count with K/M suffix."""
    if count >= 1_000_000:
        return f"{count / 1_000_000:.1f}M"
    elif count >= 1_000:
        return f"{count / 1_000:.1f}K"
    return str(count)


def main():
    parser = argparse.ArgumentParser(
        description="Check ElevenLabs quota and usage",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python3 quota.py                    # Show subscription quota
  python3 quota.py --usage            # Include usage history
  python3 quota.py --usage --days 7   # Last 7 days usage
  python3 quota.py --json             # Raw JSON output
""",
    )
    parser.add_argument("--usage", "-u", action="store_true", help="Include usage statistics")
    parser.add_argument("--days", "-d", type=int, default=30, help="Days of usage history (default: 30)")
    parser.add_argument("--json", "-j", action="store_true", help="Output raw JSON")
    parser.add_argument("--warn-pct", type=int, default=80, help="Warn if usage exceeds this percentage")

    args = parser.parse_args()

    try:
        sub = get_subscription()
        
        if args.json:
            import json
            output = {"subscription": sub}
            if args.usage:
                end_ts_ms = int(datetime.now().timestamp() * 1000)
                start_ts_ms = int((datetime.now() - timedelta(days=args.days)).timestamp() * 1000)
                output["usage"] = get_usage_stats(start_unix_ms=start_ts_ms, end_unix_ms=end_ts_ms)
            print(json.dumps(output, indent=2))
            return
        
        # Display subscription info
        used = sub.get("character_count", 0)
        limit = sub.get("character_limit", 0)
        pct = (used / limit * 100) if limit > 0 else 0
        reset_ts = sub.get("next_character_count_reset_unix")
        
        tier = sub.get("tier", "unknown")
        status = sub.get("status", "unknown")
        billing = sub.get("billing_period", "").replace("_period", "").replace("_", " ")
        voice_slots_used = sub.get("voice_slots_used", 0)
        voice_limit = sub.get("voice_limit", 0)
        pro_voice_used = sub.get("professional_voice_slots_used", 0)
        pro_voice_limit = sub.get("professional_voice_limit", 0)
        can_ivc = sub.get("can_use_instant_voice_cloning", False)
        can_pvc = sub.get("can_use_professional_voice_cloning", False)
        
        print(f"\n📊 ElevenLabs Quota")
        print("=" * 39)
        print(f"Plan:      {tier} ({status}) — {billing}")
        print(f"Characters: {format_characters(used)} / {format_characters(limit)} ({pct:.1f}%)")
        
        # Progress bar
        bar_width = 30
        filled = int(bar_width * pct / 100)
        bar = "█" * filled + "░" * (bar_width - filled)
        print(f"           [{bar}]")
        
        if reset_ts:
            reset_dt = datetime.fromtimestamp(reset_ts)
            days_until = (reset_dt - datetime.now()).days
            print(f"Resets:    {reset_dt.strftime('%Y-%m-%d')} ({days_until} days)")
        
        print(f"Voices:    {voice_slots_used} / {voice_limit} (IVC: {'✓' if can_ivc else '✗'})")
        if pro_voice_limit > 0:
            print(f"Pro Voice: {pro_voice_used} / {pro_voice_limit} (PVC: {'✓' if can_pvc else '✗'})")
        
        # Warning if approaching limit
        if pct >= args.warn_pct:
            print(f"\n⚠️  Warning: {pct:.1f}% of quota used!")
        
        # Usage stats
        if args.usage:
            end_ts_ms = int(datetime.now().timestamp() * 1000)
            start_ts_ms = int((datetime.now() - timedelta(days=args.days)).timestamp() * 1000)
            usage = get_usage_stats(start_unix_ms=start_ts_ms, end_unix_ms=end_ts_ms)
            
            print(f"\n📈 Usage (last {args.days} days)")
            print("-" * 40)
            
            time_axis = usage.get("time", [])
            usage_map = usage.get("usage", {})
            
            if time_axis and usage_map:
                # Sum total across all breakdown types
                total_chars = 0
                for key, values in usage_map.items():
                    key_total = sum(v for v in values if v)
                    total_chars += key_total
                    if key_total > 0:
                        print(f"  {key}: {format_characters(int(key_total))}")
                
                if total_chars > 0:
                    print(f"\nTotal: {format_characters(int(total_chars))} characters")
                    
                    # Show daily breakdown
                    print(f"\nDaily breakdown:")
                    for i, ts_ms in enumerate(time_axis[-7:]):  # Last 7 days
                        date = datetime.fromtimestamp(ts_ms / 1000).strftime("%Y-%m-%d")
                        day_total = sum(
                            values[len(time_axis) - 7 + i] 
                            for values in usage_map.values() 
                            if len(values) > len(time_axis) - 7 + i
                        )
                        if day_total > 0:
                            print(f"  {date}: {format_characters(int(day_total))}")
                else:
                    print("No usage in this period")
            else:
                print("No usage data available")
        
        print()
        
    except Exception as e:
        print(f"❌ Error: {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
```

### scripts/sfx.py

```python
#!/usr/bin/env python3
"""
ElevenLabs Text-to-Sound-Effects CLI

Generate sound effects from text prompts.

Usage:
    python3 sfx.py "A cat meowing loudly" -o cat.mp3
    python3 sfx.py "Thunderstorm with heavy rain" -o storm.mp3 --duration 10
    python3 sfx.py "Footsteps on gravel" -o steps.mp3 --loop
"""

import argparse
import os
import sys
import requests
from pathlib import Path


API_URL = "https://api.elevenlabs.io/v1/sound-generation"

OUTPUT_FORMATS = [
    "mp3_22050_32", "mp3_44100_64", "mp3_44100_128", "mp3_44100_192",
    "pcm_16000", "pcm_22050", "pcm_24000", "pcm_44100",
    "ulaw_8000"
]


def generate_sfx(
    text: str,
    output_path: str,
    duration: float | None = None,
    prompt_influence: float = 0.3,
    loop: bool = False,
    output_format: str = "mp3_44100_128",
    model_id: str = "eleven_text_to_sound_v2",
    api_key: str | None = None
) -> Path:
    """Generate a sound effect from text prompt."""
    
    api_key = api_key or os.environ.get("ELEVENLABS_API_KEY")
    if not api_key:
        raise ValueError("ELEVENLABS_API_KEY environment variable required")
    
    # Build request payload
    payload = {
        "text": text,
        "prompt_influence": prompt_influence,
        "model_id": model_id,
    }
    
    if duration is not None:
        if duration < 0.5 or duration > 30:
            raise ValueError("Duration must be between 0.5 and 30 seconds")
        payload["duration_seconds"] = duration
    
    if loop:
        payload["loop"] = True
    
    # Build query params
    params = {"output_format": output_format}
    
    print(f"🎵 Generating: {text[:60]}{'...' if len(text) > 60 else ''}")
    if duration:
        print(f"   Duration: {duration}s")
    if loop:
        print(f"   Looping: enabled")
    print(f"   Influence: {prompt_influence}")
    
    response = requests.post(
        API_URL,
        headers={
            "xi-api-key": api_key,
            "Content-Type": "application/json"
        },
        params=params,
        json=payload,
        timeout=120
    )
    
    if response.status_code != 200:
        error_detail = response.text
        try:
            error_json = response.json()
            if "detail" in error_json:
                error_detail = error_json["detail"]
        except:
            pass
        raise RuntimeError(f"API error {response.status_code}: {error_detail}")
    
    # Write output (path-guarded)
    from _pathguard import safe_output_path
    output = safe_output_path(output_path)
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_bytes(response.content)
    
    size_kb = len(response.content) / 1024
    print(f"✅ Saved: {output} ({size_kb:.1f} KB)")
    
    return output


def main():
    parser = argparse.ArgumentParser(
        description="Generate sound effects from text prompts using ElevenLabs",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
    %(prog)s "A cat meowing loudly" -o cat.mp3
    %(prog)s "Epic orchestral hit" -o impact.mp3 --duration 2 --influence 0.5
    %(prog)s "Ambient forest with birds" -o forest.mp3 --duration 30 --loop

Environment:
    ELEVENLABS_API_KEY    Required API key
"""
    )
    
    parser.add_argument("text", help="Text prompt describing the sound effect")
    parser.add_argument("-o", "--output", required=True, help="Output file path")
    parser.add_argument(
        "-d", "--duration",
        type=float,
        help="Duration in seconds (0.5-30, auto if not set)"
    )
    parser.add_argument(
        "--influence", "--prompt-influence",
        type=float,
        default=0.3,
        dest="prompt_influence",
        help="Prompt influence 0-1 (default: 0.3, higher = follows prompt more closely)"
    )
    parser.add_argument(
        "--loop",
        action="store_true",
        help="Create a seamlessly looping sound (v2 model only)"
    )
    parser.add_argument(
        "--format",
        default="mp3_44100_128",
        choices=OUTPUT_FORMATS,
        help="Output format (default: mp3_44100_128)"
    )
    parser.add_argument(
        "--model",
        default="eleven_text_to_sound_v2",
        help="Model ID (default: eleven_text_to_sound_v2)"
    )
    parser.add_argument(
        "--play",
        action="store_true",
        help="Play the sound after generation (macOS only)"
    )
    
    args = parser.parse_args()
    
    try:
        output_path = generate_sfx(
            text=args.text,
            output_path=args.output,
            duration=args.duration,
            prompt_influence=args.prompt_influence,
            loop=args.loop,
            output_format=args.format,
            model_id=args.model
        )
        
        if args.play:
            import subprocess
            print(f"🔊 Playing...")
            subprocess.run(["afplay", str(output_path)], check=True)
            
    except ValueError as e:
        print(f"❌ Validation error: {e}", file=sys.stderr)
        sys.exit(1)
    except RuntimeError as e:
        print(f"❌ {e}", file=sys.stderr)
        sys.exit(1)
    except KeyboardInterrupt:
        print("\n⏹️  Cancelled")
        sys.exit(130)


if __name__ == "__main__":
    main()
```

### scripts/speech.py

```python
#!/usr/bin/env python3
"""
ElevenLabs Text-to-Speech (TTS) API wrapper.

Usage (CLI):
    python3 speech.py "Hello world" -v <voice_id> -o output.mp3

Usage (Module):
    from speech import generate_speech
    audio_bytes = generate_speech("Hello", "voice_id")
"""

import argparse
import os
import sys
import requests

# Default model
DEFAULT_MODEL = "eleven_multilingual_v2"


# Supported output formats (ElevenLabs API)
OUTPUT_FORMATS = [
    "mp3_44100_128",  # default
    "mp3_44100_192",
    "mp3_44100_96",
    "mp3_44100_64",
    "mp3_44100_32",
    "mp3_24000_48",
    "mp3_22050_32",
    "opus_48000_192",  # best for AirPlay (48kHz)
    "opus_48000_128",
    "opus_48000_96",
    "opus_48000_64",
    "opus_48000_32",
    "pcm_16000",
    "pcm_22050",
    "pcm_24000",
    "alaw_8000",
]
DEFAULT_OUTPUT_FORMAT = "mp3_44100_128"


def generate_speech(
    text: str,
    voice_id: str,
    api_key: str | None = None,
    model_id: str = DEFAULT_MODEL,
    output_format: str = DEFAULT_OUTPUT_FORMAT,
    stability: float = 0.5,
    similarity_boost: float = 0.75,
    style: float = 0.0,
    use_speaker_boost: bool = True
) -> bytes:
    """Generate audio from text using ElevenLabs API."""
    
    api_key = api_key or os.environ.get("ELEVENLABS_API_KEY")
    if not api_key:
        raise ValueError("ELEVENLABS_API_KEY not set")

    url = f"https://api.elevenlabs.io/v1/text-to-speech/{voice_id}"
    
    # Add output_format as query parameter
    if output_format and output_format != DEFAULT_OUTPUT_FORMAT:
        url = f"{url}?output_format={output_format}"
    
    headers = {
        "xi-api-key": api_key,
        "Content-Type": "application/json"
    }
    
    # Process text (basic cleanup could go here, but kept raw for now)
    
    data = {
        "text": text,
        "model_id": model_id,
        "voice_settings": {
            "stability": stability,
            "similarity_boost": similarity_boost,
            "style": style,
            "use_speaker_boost": use_speaker_boost
        }
    }
    
    response = requests.post(url, headers=headers, json=data)
    
    if response.status_code != 200:
        detail = response.text
        try:
            detail = response.json().get("detail", detail)
        except:
            pass
        raise RuntimeError(f"ElevenLabs API error {response.status_code}: {detail}")
    
    # Extract character cost from response headers
    char_cost = response.headers.get("character-cost")
    character_cost = int(char_cost) if char_cost else None
        
    return response.content, character_cost


def main():
    parser = argparse.ArgumentParser(description="Generate speech using ElevenLabs TTS")
    parser.add_argument("text", help="Text to speak")
    parser.add_argument("-v", "--voice-id", required=True, help="Voice ID")
    parser.add_argument("-o", "--output", required=True, help="Output audio file")
    parser.add_argument("--model", default=DEFAULT_MODEL, help="Model ID")
    parser.add_argument(
        "--format",
        default=DEFAULT_OUTPUT_FORMAT,
        choices=OUTPUT_FORMATS,
        help=f"Output format (default: {DEFAULT_OUTPUT_FORMAT})",
    )
    parser.add_argument("--stability", type=float, default=0.5)
    parser.add_argument("--similarity", type=float, default=0.75)
    parser.add_argument("--style", type=float, default=0.0)
    parser.add_argument("--speaker-boost", action=argparse.BooleanOptionalAction, default=True)

    args = parser.parse_args()

    try:
        audio, character_cost = generate_speech(
            text=args.text,
            voice_id=args.voice_id,
            model_id=args.model,
            output_format=args.format,
            stability=args.stability,
            similarity_boost=args.similarity,
            style=args.style,
            use_speaker_boost=args.speaker_boost,
        )

        from _pathguard import safe_output_path
        out = safe_output_path(args.output)
        out.parent.mkdir(parents=True, exist_ok=True)
        with open(out, "wb") as f:
            f.write(audio)

        # Output includes character cost for tracking
        print(f"Generated: {out}")
        if character_cost is not None:
            print(f"character_cost={character_cost}")

    except Exception as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
```

### scripts/voiceclone.py

```python
#!/usr/bin/env python3
"""
ElevenLabs Instant Voice Cloning (IVC) API wrapper.

Usage (CLI):
    python3 voiceclone.py --name "MyVoice" --files audio1.mp3 audio2.mp3 --language de
    python3 voiceclone.py --name "MyVoice" --files *.m4a --description "German male voice"

Usage (Module):
    from voiceclone import clone_voice
    voice_id = clone_voice("MyVoice", ["audio1.mp3", "audio2.mp3"], language="de")
"""

import argparse
import os
import sys
import requests
from pathlib import Path

DEFAULT_SAMPLE_DIR = Path.home() / ".openclaw" / "elevenlabs" / "voiceclone-samples"
ALLOWED_EXTENSIONS = {".mp3", ".m4a", ".wav", ".ogg", ".flac", ".webm"}
MAX_FILE_MB = 50


def _resolve_sample_path(file_path: str, *, sample_dir: Path) -> Path:
    p = Path(file_path)

    base = sample_dir.expanduser().resolve()
    # Interpret relative paths as relative to sample_dir (not CWD)
    resolved = (p.expanduser().resolve() if p.is_absolute() else (base / p).resolve())

    try:
        if not resolved.is_relative_to(base):
            raise ValueError(
                f"Refusing to read '{file_path}'. Put samples under {base}."
            )
    except AttributeError:
        # Python <3.9 fallback
        if str(resolved).startswith(str(base) + "/") is False and resolved != base:
            raise ValueError(
                f"Refusing to read '{file_path}'. Put samples under {base}."
            )

    return resolved


def clone_voice(
    name: str,
    files: list[str],
    api_key: str | None = None,
    description: str | None = None,
    labels: dict[str, str] | None = None,
    remove_background_noise: bool = False,
    sample_dir: str | None = None,
) -> dict:
    """
    Create an instant voice clone from audio samples.
    
    Args:
        name: Display name for the voice
        files: List of paths to audio files (mp3, m4a, wav, etc.)
        api_key: ElevenLabs API key (defaults to ELEVENLABS_API_KEY env)
        description: Optional description of the voice
        labels: Optional dict with keys like 'language', 'accent', 'gender', 'age'
        remove_background_noise: Whether to apply audio isolation
        
    Returns:
        dict with 'voice_id' and 'requires_verification'
    """
    api_key = api_key or os.environ.get("ELEVENLABS_API_KEY")
    if not api_key:
        raise ValueError("ELEVENLABS_API_KEY not set")

    url = "https://api.elevenlabs.io/v1/voices/add"
    
    headers = {
        "xi-api-key": api_key,
    }
    
    # Prepare multipart form data
    form_data = {
        "name": (None, name),
        "remove_background_noise": (None, str(remove_background_noise).lower()),
    }
    
    if description:
        form_data["description"] = (None, description)
    
    # Add labels as JSON string if provided
    if labels:
        import json
        form_data["labels"] = (None, json.dumps(labels))
    
    # Resolve sample directory and validate file paths.
    sample_base = Path(sample_dir).expanduser() if sample_dir else DEFAULT_SAMPLE_DIR
    sample_base.mkdir(parents=True, exist_ok=True)

    # Add audio files
    file_handles = []
    resolved_paths: list[Path] = []
    try:
        for file_path in files:
            path = _resolve_sample_path(
                file_path,
                sample_dir=sample_base,
            )
            if not path.exists():
                raise FileNotFoundError(f"Audio file not found: {file_path}")

            suffix = path.suffix.lower()
            if suffix not in ALLOWED_EXTENSIONS:
                raise ValueError(
                    f"Unsupported file type: {suffix}. Allowed: {', '.join(sorted(ALLOWED_EXTENSIONS))}"
                )

            size_mb = path.stat().st_size / (1024 * 1024)
            if size_mb > MAX_FILE_MB:
                raise ValueError(f"File too large: {file_path} ({size_mb:.1f} MB > {MAX_FILE_MB} MB)")

            resolved_paths.append(path)

            # Determine MIME type
            mime_types = {
                ".mp3": "audio/mpeg",
                ".m4a": "audio/x-m4a",
                ".wav": "audio/wav",
                ".ogg": "audio/ogg",
                ".flac": "audio/flac",
                ".webm": "audio/webm",
            }
            mime_type = mime_types.get(suffix, "audio/mpeg")

            fh = open(path, "rb")
            file_handles.append(fh)
            form_data[f"files"] = (path.name, fh, mime_type)
        
        # Need to use files parameter for multiple files with same key
        # Rebuild as list of tuples for requests
        files_list = []
        for key, value in form_data.items():
            if key != "files":
                files_list.append((key, value))
        
        # Add all audio files with the same "files" key
        for i, path in enumerate(resolved_paths):
            suffix = path.suffix.lower()
            mime_types = {
                ".mp3": "audio/mpeg",
                ".m4a": "audio/x-m4a", 
                ".wav": "audio/wav",
                ".ogg": "audio/ogg",
                ".flac": "audio/flac",
                ".webm": "audio/webm",
            }
            mime_type = mime_types.get(suffix, "audio/mpeg")
            files_list.append(("files", (path.name, file_handles[i], mime_type)))
        
        response = requests.post(url, headers=headers, files=files_list)
        
    finally:
        for fh in file_handles:
            fh.close()
    
    if response.status_code != 200:
        raise RuntimeError(f"ElevenLabs API error {response.status_code}: {response.text}")
    
    return response.json()


def main():
    parser = argparse.ArgumentParser(
        description="Create an instant voice clone via ElevenLabs API",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  # Clone from multiple audio files
  python3 voiceclone.py --name "Andi" --files audio1.m4a audio2.m4a audio3.m4a

  # With language label
  python3 voiceclone.py --name "Andi" --files *.m4a --language de --gender male

  # With description and noise removal
  python3 voiceclone.py --name "Andi" --files *.m4a --description "German male voice" --denoise
""",
    )
    parser.add_argument("--name", "-n", required=True, help="Name for the cloned voice")
    parser.add_argument("--files", "-f", nargs="+", required=True, help="Audio file(s) for cloning")
    parser.add_argument("--description", "-d", help="Description of the voice")
    parser.add_argument("--language", "-l", help="Language label (e.g., 'de', 'en')")
    parser.add_argument("--accent", help="Accent label (e.g., 'german', 'british')")
    parser.add_argument("--gender", "-g", help="Gender label ('male' or 'female')")
    parser.add_argument("--age", help="Age label (e.g., 'young', 'middle_aged', 'old')")
    parser.add_argument("--denoise", action="store_true", help="Remove background noise from samples")
    parser.add_argument(
        "--sample-dir",
        help=(
            "Directory containing audio samples. Defaults to ~/.openclaw/elevenlabs/voiceclone-samples. "
            "Relative paths are resolved against this directory."
        ),
    )
    parser.add_argument("--json", action="store_true", help="Output raw JSON response")

    args = parser.parse_args()

    # Build labels dict from provided options
    labels = {}
    if args.language:
        labels["language"] = args.language
    if args.accent:
        labels["accent"] = args.accent
    if args.gender:
        labels["gender"] = args.gender
    if args.age:
        labels["age"] = args.age

    try:
        result = clone_voice(
            name=args.name,
            files=args.files,
            description=args.description,
            labels=labels if labels else None,
            remove_background_noise=args.denoise,
            sample_dir=args.sample_dir,
        )
        
        if args.json:
            import json
            print(json.dumps(result, indent=2))
        else:
            print(f"✅ Voice cloned successfully!")
            print(f"   Name: {args.name}")
            print(f"   Voice ID: {result['voice_id']}")
            if result.get("requires_verification"):
                print("   ⚠️  Voice requires verification")
                
    except Exception as e:
        print(f"❌ Error: {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
```

### scripts/voices.py

```python
#!/usr/bin/env python3
"""List available ElevenLabs voices.

Default output is a human-readable table.
Use `--json` to print the raw API response (for programmatic use).
"""

import argparse
import json
import os
import sys

import requests

API_URL = "https://api.elevenlabs.io/v1/voices"


def main():
    parser = argparse.ArgumentParser(description="List ElevenLabs voices")
    parser.add_argument("--json", action="store_true", help="Print raw JSON response")
    args = parser.parse_args()

    api_key = os.environ.get("ELEVENLABS_API_KEY")
    if not api_key:
        print("Error: ELEVENLABS_API_KEY not set", file=sys.stderr)
        sys.exit(1)

    try:
        response = requests.get(API_URL, headers={"xi-api-key": api_key}, timeout=30)
        response.raise_for_status()
        data = response.json()

        if args.json:
            print(json.dumps(data, indent=2))
            return

        voices = data.get("voices", [])
        print(f"{'NAME':<30} {'ID':<25} {'CATEGORY':<15} {'LABELS'}")
        print("-" * 100)

        for v in sorted(voices, key=lambda x: x.get("name")):
            name = v.get("name")
            vid = v.get("voice_id")
            category = v.get("category")
            labels = v.get("labels", {})
            label_str = ", ".join(f"{k}={v}" for k, v in labels.items())

            print(f"{name:<30} {vid:<25} {category:<15} {label_str}")

    except BrokenPipeError:
        # Allow piping to tools like `head` without stack traces.
        sys.exit(0)
    except Exception as e:
        print(f"Error fetching voices: {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
```

