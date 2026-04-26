---
name: sergei-mikhailov-stt
description: Speech recognition from voice messages. Use when you need to convert a voice message to text.
metadata: {"openclaw": {"requires": {"bins": ["ffmpeg", "python3"], "env": ["YANDEX_API_KEY", "YANDEX_FOLDER_ID"]}, "primaryEnv": "YANDEX_API_KEY"}}
---

# Speech to Text Skill for OpenClaw

## Purpose

This skill recognizes speech from voice messages sent via any messenger connected to OpenClaw, using various STT providers, including Yandex SpeechKit.

## When to Activate

Use this skill when:
- The user sends a voice message via any messenger connected to OpenClaw
- You need to convert speech to text
- Audio file transcription is required
- A text version of a voice message is needed

## How It Works

### 1. Receive the audio file from OpenClaw
- OpenClaw provides a local path to the audio file
- Verify the file exists at the given path
- Validate the file format (OGG, WAV, MP3)
- Check file size (maximum 50 MB)

Example path from OpenClaw:
```
/home/user_folder/.openclaw/media/inbound/file_1---9a53bac2-0392-41e7-8300-1c08e8eec027.ogg
```

### 2. Audio processing
- Validate the audio file at the local path
- Convert to a supported format if needed using ffmpeg
- Verify audio quality

### 3. Speech recognition
- Use the default provider (Yandex SpeechKit)
- If recognition fails, try alternative providers
- Return the recognized text with confidence information

### 4. Result handling
- Format the recognized text
- Include the detected language
- Provide metadata if needed

## Installation

### 1. Install the skill

```bash
clawhub install sergei-mikhailov-stt
```

The skill will be placed at `~/.openclaw/workspace/skills/sergei-mikhailov-stt/`.

### 2. Install Python dependencies

Navigate to the installed skill folder and install dependencies into a virtual environment:

```bash
cd ~/.openclaw/workspace/skills/sergei-mikhailov-stt
```

On Debian/Ubuntu, first install the venv package if not already present:
```bash
sudo apt install python3-venv
```

Then create and activate the virtual environment:
```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

> On modern Debian/Ubuntu systems (Python 3.12+), installing packages system-wide is restricted. Use the virtual environment as shown above.

## Configuration

### 1. Set API keys (recommended — via OpenClaw config)

Add credentials to `~/.openclaw/openclaw.json`:
```json
{
  "skills": {
    "entries": {
      "sergei-mikhailov-stt": {
        "env": {
          "YANDEX_API_KEY": "your_api_key_here",
          "YANDEX_FOLDER_ID": "your_folder_id_here"
        }
      }
    }
  }
}
```

### 2. Alternative — via `.env` file
Copy and edit the example file inside the skill folder:
```bash
cp assets/.env.example .env
```
```
YANDEX_API_KEY=your_api_key_here
YANDEX_FOLDER_ID=your_folder_id_here
STT_DEFAULT_PROVIDER=yandex
```

### 3. Restart OpenClaw to apply changes

```bash
openclaw gateway stop && openclaw gateway start
```

### 4. Provider configuration (optional)
In `config.json`, set parameters for each provider:
```json
{
  "default_provider": "yandex",
  "providers": {
    "yandex": {
      "api_key": "${YANDEX_API_KEY}",
      "folder_id": "${YANDEX_FOLDER_ID}",
      "lang": "ru-RU"
    }
  }
}
```

## Adding a New STT Provider

### 1. Create the provider class
```python
# scripts/providers/new_provider.py
from .base_provider import BaseSTTProvider

class NewProvider(BaseSTTProvider):
    name = "new_provider"

    def recognize(self, audio_file_path: str, language: str = 'ru-RU') -> str:
        # Recognition implementation
        pass

    def validate_config(self, config: dict) -> bool:
        # Configuration validation
        pass

    def get_supported_formats(self) -> list:
        return ['ogg', 'wav', 'mp3']
```

### 2. Register the provider
Add to `scripts/stt_processor.py` in the `_get_provider` method:
```python
if provider_name == 'new_provider':
    return NewProvider(provider_config)
```

### 3. Update configuration
Add the new provider section to `config.json`:
```json
{
  "providers": {
    "new_provider": {
      "api_key": "${NEW_PROVIDER_API_KEY}",
      "model": "latest"
    }
  }
}
```

## Usage Examples

### Basic scenario
```
User: [sends a voice message]
OpenClaw: Recognized text: "Hello, how are you?"
```

### With language specified
```
User: Transcribe this English voice message
OpenClaw: Recognized text (en-US): "Hello, how are you today?"
```

### With metadata
```
User: Analyze this voice message
OpenClaw: Recognized text: "Meeting tomorrow at 3 PM"
Language: ru-RU
Confidence: 95%
Provider: Yandex SpeechKit
```

## Error Handling

When the skill returns an error, explain it to the user in plain language and suggest a concrete next step. Do not show raw error messages or stack traces.

| Error | Say to the user | Next step |
|-------|----------------|-----------|
| `File too large` | "The voice message is too long — maximum is about 30 seconds for now." | Ask them to send a shorter message |
| `Unsupported format` | "This audio format is not supported." | Tell them supported formats: OGG, WAV, MP3, M4A, FLAC, AAC |
| `API key invalid / HTTP 401` | "There's a problem with the Yandex SpeechKit API key." | Ask owner to check `YANDEX_API_KEY` in openclaw.json |
| `Folder access denied / HTTP 403` | "Access to Yandex SpeechKit is denied." | Ask owner to verify the service account has `ai.speechkit.user` role |
| `Too many requests / HTTP 429` | "Yandex SpeechKit is rate-limiting us right now." | Try again in a few seconds |
| `FFmpeg not found` | "Audio conversion tool (FFmpeg) is not installed on the server." | Owner needs to run `brew install ffmpeg` or `apt install ffmpeg` |
| `API request timed out` | "Yandex SpeechKit did not respond in time." | Try again; if it repeats, the service may be down |
| `Missing YANDEX_API_KEY` | "The skill is not configured yet — API keys are missing." | Owner needs to add keys to `~/.openclaw/openclaw.json` |

### Troubleshooting (for the owner)
1. Verify API key configuration in `~/.openclaw/openclaw.json`
2. Ensure ffmpeg is installed: `ffmpeg -version`
3. Check Yandex Cloud service account has role `ai.speechkit.user`
4. Check gateway logs: `openclaw logs`

## Limitations

- Maximum file size: 50 MB
- Yandex SpeechKit v1 sync API limit: 1 MB per request
- Supported formats: OGG, WAV, MP3, M4A, FLAC, AAC
- Languages: Russian (ru-RU), English (en-US)
- Processing time: up to 5 minutes
- Maximum audio duration: 30 minutes

## Requirements

- Python 3.8+
- FFmpeg
- Configured API keys for STT providers

## Result Metadata

On successful recognition:
```json
{
  "text": "Recognized text",
  "language": "ru-RU",
  "confidence": 0.95,
  "provider": "yandex",
  "processing_time": 2.5
}
```

## [Additional Markdown]

### README.md

# Speech to Text Skill for OpenClaw

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Python 3.8+](https://img.shields.io/badge/python-3.8+-blue.svg)](https://www.python.org/downloads/)
[![OpenClaw](https://img.shields.io/badge/OpenClaw-Skill-green.svg)](https://openclaw.ai)

An OpenClaw skill that transcribes voice messages to text using Yandex SpeechKit (with an extensible architecture for other providers).

Works with any messenger connected to OpenClaw. OpenClaw receives the voice file, saves it locally, and passes the path to this skill. The skill converts audio to text and returns the result.

Example path OpenClaw provides:
```
~/.openclaw/media/inbound/file_1---9a53bac2-0392-41e7-8300-1c08e8eec027.ogg
```

---

## Prerequisites

Before installing, make sure you have:

- **Python 3.8+** — `python3 --version`
- **FFmpeg** — required for audio conversion ([install guide](https://ffmpeg.org/download.html))
- **Node.js** — required for the ClawHub CLI
- **Yandex Cloud account** — to get your API key for Yandex SpeechKit ([Yandex Cloud Console](https://console.yandex.cloud))

Install FFmpeg if missing:
```bash
# macOS
brew install ffmpeg

# Ubuntu / Debian
sudo apt update && sudo apt install -y ffmpeg

# Windows — download from https://ffmpeg.org/download.html and add to PATH
```

---

## Installation

### Step 1 — Install the ClawHub CLI

```bash
npm install -g clawhub
# or
pnpm add -g clawhub
```

### Step 2 — Install the skill

Run this from your OpenClaw workspace directory (or any directory — the skill installs into `./skills/`):

```bash
clawhub install sergei-mikhailov-stt
```

The skill will be placed at `./skills/sergei-mikhailov-stt/`.

> If you have an OpenClaw workspace configured, `clawhub` will automatically use `<workspace>/skills/` as the destination.

### Step 3 — Install Python dependencies

Navigate to the installed skill folder and install dependencies:

```bash
cd skills/sergei-mikhailov-stt
pip install -r requirements.txt
```

---

## Configuration

The skill requires two environment variables to work:

| Variable | Description |
|----------|-------------|
| `YANDEX_API_KEY` | Your Yandex SpeechKit API key |
| `YANDEX_FOLDER_ID` | Your Yandex Cloud folder (project) ID |

### Option A — Via `~/.openclaw/openclaw.json` (recommended)

This is the OpenClaw-native way. Add the variables to your OpenClaw configuration file:

```json
{
  "skills": {
    "entries": {
      "sergei-mikhailov-stt": {
        "env": {
          "YANDEX_API_KEY": "your_api_key_here",
          "YANDEX_FOLDER_ID": "your_folder_id_here"
        }
      }
    }
  }
}
```

OpenClaw will inject these variables when the skill runs, without exposing them in the skill folder.

### Option B — Via `.env` file in the skill folder

```bash
cd skills/sergei-mikhailov-stt
cp assets/.env.example .env
```

Edit `.env`:
```
YANDEX_API_KEY=your_api_key_here
YANDEX_FOLDER_ID=your_folder_id_here
STT_DEFAULT_PROVIDER=yandex
```

### Option C — Via `config.json` in the skill folder

```bash
cd skills/sergei-mikhailov-stt
cp assets/config.example.json config.json
```

Edit `config.json` and fill in `api_key` and `folder_id` under the `yandex` provider section.

> **Note:** The skill is gated — OpenClaw will not load it until `YANDEX_API_KEY` and `YANDEX_FOLDER_ID` are set (via any of the options above).

---

## How to Get a Yandex API Key

1. Open [Yandex Cloud Console](https://console.yandex.cloud)
2. Create a project (folder) if you don't have one — note the **Folder ID**
3. Go to **Service Accounts** → create a service account with the `ai.speechkit.user` role
4. Go to **API Keys** → create an API key for the service account — note the **API Key**
5. Make sure SpeechKit is enabled in your project

---

## Usage

Once installed and configured, start a new OpenClaw session. The skill activates automatically when you:

- Send a voice message via any messenger while OpenClaw is connected
- Ask the assistant to transcribe a voice message
- Provide a path to an audio file for transcription

OpenClaw will automatically pass the file path to this skill. No manual invocation is needed.

### Examples

```
User: [sends a voice message]
OpenClaw: Recognized text: "Meeting tomorrow at 3 PM"

User: Transcribe this English voice message
OpenClaw: Recognized text (en-US): "Hello, how are you today?"
```

---

## Updating the Skill

```bash
clawhub install sergei-mikhailov-stt --force
cd skills/sergei-mikhailov-stt
pip install -r requirements.txt
```

Then start a new OpenClaw session to pick up the update.

---

## Architecture

```
┌─────────────────┐    ┌──────────────────┐    ┌─────────────────┐
│   OpenClaw      │───▶│  STT Processor   │───▶│  STT Provider   │
│                 │    │                  │    │                 │
│ • Messenger API │    │ • Audio Handler  │    │ • Yandex API    │
│ • File Manager  │    │ • Config Manager │    │ • (extensible)  │
│ • Skill Router  │    │ • Error Handler  │    │                 │
└─────────────────┘    └──────────────────┘    └─────────────────┘
```

### Core Modules

- **`scripts/stt_processor.py`** — main orchestrator, entry point for OpenClaw
- **`scripts/audio_processor.py`** — audio conversion and validation via FFmpeg
- **`scripts/config_manager.py`** — loads config from JSON + env variables
- **`scripts/providers/`** — STT provider implementations (Yandex SpeechKit; extensible)

---

## Project Structure

```
sergei-mikhailov-stt/
├── SKILL.md                    # OpenClaw skill metadata and instructions
├── README.md                   # This file
├── LICENSE                     # MIT license
├── requirements.txt            # Python dependencies
├── scripts/
│   ├── stt_processor.py        # Main STT orchestrator
│   ├── audio_processor.py      # Audio conversion via FFmpeg
│   ├── config_manager.py       # Configuration management
│   └── providers/
│       ├── __init__.py
│       ├── base_provider.py    # Abstract base class for providers
│       └── yandex_speechkit.py # Yandex SpeechKit integration
└── assets/
    ├── config.example.json     # Configuration template
    └── .env.example            # Environment variables template
```

---

## Adding a Custom STT Provider

### 1. Create the provider class

```python
# scripts/providers/your_provider.py
from .base_provider import BaseSTTProvider
from typing import Dict, Any, List

class YourProvider(BaseSTTProvider):
    name = "your_provider"

    def __init__(self, config: Dict[str, Any]):
        super().__init__(config)
        self.api_key = config.get('api_key')

    def recognize(self, audio_file_path: str, language: str = 'ru-RU') -> str:
        # Your implementation here
        pass

    def validate_config(self, config: Dict[str, Any]) -> bool:
        return bool(config.get('api_key'))

    def get_supported_formats(self) -> List[str]:
        return ['ogg', 'wav', 'mp3']
```

### 2. Register the provider

In `scripts/stt_processor.py`, add to the `_get_provider` method:

```python
from providers.your_provider import YourProvider

if provider_name == 'your_provider':
    return YourProvider(provider_config)
```

### 3. Add provider configuration

In `config.json`:

```json
{
  "providers": {
    "your_provider": {
      "api_key": "${YOUR_PROVIDER_API_KEY}",
      "timeout": 30
    }
  }
}
```

---

## Troubleshooting

**Skill does not appear in OpenClaw**
- Check that `YANDEX_API_KEY` and `YANDEX_FOLDER_ID` are set — the skill is gated on these
- Check that `python3` and `ffmpeg` are on your PATH
- Start a new OpenClaw session after installation

**FFmpeg not found**
```bash
ffmpeg -version          # check
brew install ffmpeg      # macOS
sudo apt install ffmpeg  # Ubuntu/Debian
```

**API key errors**
- Verify the key and folder ID in your config
- Ensure the service account has the `ai.speechkit.user` role
- Check your Yandex Cloud account balance

**File too large**
- Yandex SpeechKit v1 sync API limit is 1 MB per request
- For longer recordings, consider upgrading to the async API

**Enable debug logging**
```bash
python -m scripts.stt_processor --file audio.ogg --verbose
```

---

## Development

For contributors who want to work with the source directly:

```bash
git clone https://github.com/bzSega/sergei-mikhailov-stt.git
cd sergei-mikhailov-stt
pip install -r requirements.txt
cp assets/.env.example .env
# Edit .env with your credentials
```

Please follow PEP 8 and add docstrings to all public functions. Pull requests are welcome.

---

## Limitations

- Yandex SpeechKit v1 sync API: 1 MB per request (~30 seconds of voice)
- Supported formats: OGG, WAV, MP3, M4A, FLAC, AAC
- Languages: Russian (`ru-RU`), English (`en-US`)

---

## License

MIT License — see [LICENSE](LICENSE) for details.

## Author

**Sergei Mikhailov** — [github.com/bzSega](https://github.com/bzSega)

Issues: [github.com/bzSega/sergei-mikhailov-stt/issues](https://github.com/bzSega/sergei-mikhailov-stt/issues)

## Acknowledgements

- Yandex for the SpeechKit API
- The OpenClaw community


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "bzsega",
  "slug": "sergei-mikhailov-stt",
  "displayName": "Speech to Text Skill for OpenClaw",
  "latest": {
    "version": "1.0.4",
    "publishedAt": 1771836851682,
    "commit": "https://github.com/openclaw/skills/commit/db1ace98432889e82a74d4ed5a66c604c5f0618b"
  },
  "history": []
}
```

### assets/config.example.json

```json
{
  "default_provider": "yandex",
  "providers": {
    "yandex": {
      "api_key": "YOUR_YANDEX_API_KEY",
      "folder_id": "YOUR_FOLDER_ID",
      "lang": "ru-RU",
      "model": "general",
      "timeout": 30
    },
    "google": {
      "credentials_path": "${GOOGLE_CREDENTIALS_PATH}",
      "project_id": "${GOOGLE_PROJECT_ID}",
      "lang": "ru-RU",
      "model": "latest_long"
    },
    "openai": {
      "api_key": "${OPENAI_API_KEY}",
      "model": "whisper-1",
      "lang": "ru"
    }
  },
  "audio": {
    "temp_dir": "./temp",
    "format": "oggopus",
    "sample_rate": 48000,
    "max_file_size_mb": 50,
    "supported_formats": ["ogg", "wav", "mp3"]
  },
  "logging": {
    "level": "INFO",
    "format": "%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    "file": "logs/skill.log"
  }
}
```

### requirements.txt

```text
# Основные зависимости для Telegram STT Skill
python-dotenv>=1.0.0
requests>=2.31.0
urllib3>=1.26.0
```

### scripts/audio_processor.py

```python
#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Audio file processing module using FFmpeg.

This module handles:
1. Audio format conversion
2. Audio normalization
3. File format and size validation
4. Audio preparation for STT providers
"""

import subprocess
import os
import logging
import tempfile
import time
import json
from pathlib import Path
from typing import Dict, Any


logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class AudioProcessor:
    """
    Handles audio file processing using FFmpeg.

    Provides audio conversion between formats, file metadata extraction,
    and preparation of audio data for STT providers.
    """

    def __init__(self) -> None:
        """
        Initialize the audio processor.

        Raises:
            RuntimeError: If FFmpeg is not installed
        """
        self.ffmpeg_available = self.check_ffmpeg_installed()
        if not self.ffmpeg_available:
            raise RuntimeError(
                "FFmpeg not found. Please install FFmpeg to process audio. "
                "Instructions: https://ffmpeg.org/download.html"
            )
        logger.info("AudioProcessor initialized, FFmpeg is available")

    def check_ffmpeg_installed(self) -> bool:
        """
        Check whether FFmpeg is installed on the system.

        Returns:
            bool: True if FFmpeg is installed, False otherwise
        """
        try:
            result = subprocess.run(
                ['ffmpeg', '-version'],
                capture_output=True,
                text=True,
                timeout=10
            )
            if result.returncode == 0:
                logger.info("FFmpeg found on the system")
                return True
            else:
                logger.error("FFmpeg did not respond correctly")
                return False
        except (subprocess.TimeoutExpired, FileNotFoundError) as e:
            logger.error(f"FFmpeg not found: {e}")
            return False
        except Exception as e:
            logger.error(f"Error checking FFmpeg: {e}")
            return False

    def convert_to_wav(self, input_file: str, output_file: str, sample_rate: int = 48000) -> str:
        """
        Convert an audio file to WAV format.

        Args:
            input_file: Path to the input file
            output_file: Path to the output WAV file
            sample_rate: Sample rate in Hz (default: 48000)

        Returns:
            str: Path to the created WAV file

        Raises:
            FileNotFoundError: If the input file is not found
            RuntimeError: If conversion fails
        """
        if not os.path.exists(input_file):
            raise FileNotFoundError(f"Input file not found: {input_file}")

        logger.info(f"Converting {input_file} to WAV format")

        os.makedirs(os.path.dirname(output_file), exist_ok=True)

        try:
            cmd = [
                'ffmpeg',
                '-i', input_file,
                '-ar', str(sample_rate),    # sample rate
                '-ac', '1',                 # mono
                '-c:a', 'pcm_s16le',        # PCM 16-bit little endian
                '-y',                       # overwrite if exists
                output_file
            ]

            logger.debug(f"Running command: {' '.join(cmd)}")

            result = subprocess.run(
                cmd,
                capture_output=True,
                text=True,
                timeout=300  # 5-minute timeout
            )

            if result.returncode != 0:
                error_msg = f"FFmpeg error: {result.stderr}"
                logger.error(error_msg)
                raise RuntimeError(error_msg)

            if not os.path.exists(output_file):
                raise RuntimeError("Output file was not created")

            logger.info(f"Conversion completed: {output_file}")
            return output_file

        except subprocess.TimeoutExpired:
            error_msg = "Audio conversion timed out"
            logger.error(error_msg)
            raise RuntimeError(error_msg)
        except Exception as e:
            error_msg = f"Audio conversion error: {e}"
            logger.error(error_msg)
            raise RuntimeError(error_msg)

    def convert_ogg_to_wav(self, input_file: str, output_file: str = None) -> str:
        """
        Specialized conversion from OGG Opus to WAV format.

        Args:
            input_file: Path to the OGG file
            output_file: Path to the output WAV file (optional)

        Returns:
            str: Path to the created WAV file

        Raises:
            FileNotFoundError: If the input file is not found
            RuntimeError: If conversion fails
        """
        if not os.path.exists(input_file):
            raise FileNotFoundError(f"OGG file not found: {input_file}")

        if output_file is None:
            output_file = self.generate_temp_filename(input_file, "wav")

        logger.info(f"Converting OGG to WAV: {input_file} -> {output_file}")

        cmd = [
            'ffmpeg',
            '-i', input_file,
            '-ar', '48000',     # 48 kHz sample rate
            '-ac', '1',         # mono
            '-c:a', 'pcm_s16le',
            '-y',
            output_file
        ]

        try:
            logger.debug(f"Running OGG->WAV command: {' '.join(cmd)}")

            result = subprocess.run(
                cmd,
                capture_output=True,
                text=True,
                timeout=300
            )

            if result.returncode != 0:
                error_msg = f"OGG to WAV conversion error: {result.stderr}"
                logger.error(error_msg)
                raise RuntimeError(error_msg)

            if not os.path.exists(output_file):
                raise RuntimeError("WAV file was not created")

            logger.info(f"OGG successfully converted to WAV: {output_file}")
            return output_file

        except subprocess.TimeoutExpired:
            error_msg = "OGG to WAV conversion timed out"
            logger.error(error_msg)
            raise RuntimeError(error_msg)
        except Exception as e:
            error_msg = f"OGG to WAV conversion error: {e}"
            logger.error(error_msg)
            raise RuntimeError(error_msg)

    def convert_to_ogg_opus(self, input_file: str, output_file: str) -> str:
        """
        Convert an audio file to OGG Opus format.

        Args:
            input_file: Path to the input file
            output_file: Path to the output OGG file

        Returns:
            str: Path to the created OGG file

        Raises:
            FileNotFoundError: If the input file is not found
            RuntimeError: If conversion fails
        """
        if not os.path.exists(input_file):
            raise FileNotFoundError(f"Input file not found: {input_file}")

        logger.info(f"Converting {input_file} to OGG Opus format")

        output_dir = os.path.dirname(output_file)
        if output_dir:
            os.makedirs(output_dir, exist_ok=True)

        cmd = [
            'ffmpeg',
            '-i', input_file,
            '-ar', '48000',
            '-ac', '1',
            '-c:a', 'libopus',
            '-y',
            output_file
        ]

        try:
            logger.debug(f"Running command: {' '.join(cmd)}")

            result = subprocess.run(
                cmd,
                capture_output=True,
                text=True,
                timeout=300
            )

            if result.returncode != 0:
                error_msg = f"FFmpeg error: {result.stderr}"
                logger.error(error_msg)
                raise RuntimeError(error_msg)

            if not os.path.exists(output_file):
                raise RuntimeError("Output OGG file was not created")

            logger.info(f"OGG Opus conversion successful: {output_file}")
            return output_file

        except subprocess.TimeoutExpired:
            error_msg = "Audio to OGG Opus conversion timed out"
            logger.error(error_msg)
            raise RuntimeError(error_msg)
        except RuntimeError:
            raise
        except Exception as e:
            error_msg = f"OGG Opus conversion error: {e}"
            logger.error(error_msg)
            raise RuntimeError(error_msg)

    def get_audio_info(self, file_path: str) -> Dict[str, Any]:
        """
        Get metadata for an audio file.

        Args:
            file_path: Path to the audio file

        Returns:
            Dict[str, Any]: Dictionary with file metadata

        Raises:
            FileNotFoundError: If the file is not found
            RuntimeError: If metadata extraction fails
        """
        if not os.path.exists(file_path):
            raise FileNotFoundError(f"File not found: {file_path}")

        logger.debug(f"Getting file info: {file_path}")

        try:
            cmd = [
                'ffprobe',
                '-v', 'quiet',
                '-print_format', 'json',
                '-show_format',
                '-show_streams',
                file_path
            ]

            result = subprocess.run(
                cmd,
                capture_output=True,
                text=True,
                timeout=30
            )

            if result.returncode != 0:
                error_msg = f"ffprobe error: {result.stderr}"
                logger.error(error_msg)
                raise RuntimeError(error_msg)

            probe_data = json.loads(result.stdout)

            info = {
                'file_path': file_path,
                'file_size': os.path.getsize(file_path),
                'duration': None,
                'format': None,
                'bit_rate': None,
                'sample_rate': None,
                'channels': None,
                'codec': None
            }

            if 'format' in probe_data:
                format_info = probe_data['format']
                info['duration'] = float(format_info.get('duration', 0))
                info['format'] = format_info.get('format_name', 'unknown')
                info['bit_rate'] = int(format_info.get('bit_rate', 0)) if format_info.get('bit_rate') else None

            if 'streams' in probe_data:
                for stream in probe_data['streams']:
                    if stream.get('codec_type') == 'audio':
                        info['sample_rate'] = int(stream.get('sample_rate', 0)) if stream.get('sample_rate') else None
                        info['channels'] = stream.get('channels', 0)
                        info['codec'] = stream.get('codec_name', 'unknown')
                        break

            logger.debug(f"File info retrieved: {info}")
            return info

        except subprocess.TimeoutExpired:
            error_msg = "Timed out while getting file info"
            logger.error(error_msg)
            raise RuntimeError(error_msg)
        except json.JSONDecodeError as e:
            error_msg = f"Failed to parse ffprobe JSON output: {e}"
            logger.error(error_msg)
            raise RuntimeError(error_msg)
        except Exception as e:
            error_msg = f"Error getting file info: {e}"
            logger.error(error_msg)
            raise RuntimeError(error_msg)

    def generate_temp_filename(self, original_path: str, extension: str = "wav") -> str:
        """
        Generate a temporary filename based on the original file path.

        Args:
            original_path: Original file path
            extension: Extension for the new file

        Returns:
            str: Path to the temporary file
        """
        original_name = Path(original_path).stem
        timestamp = int(time.time())
        temp_name = f"{original_name}_{timestamp}.{extension}"

        temp_dir = tempfile.gettempdir()
        temp_path = os.path.join(temp_dir, "stt_audio", temp_name)

        os.makedirs(os.path.dirname(temp_path), exist_ok=True)

        logger.debug(f"Generated temp filename: {temp_path}")
        return temp_path

    def cleanup_temp_file(self, file_path: str) -> None:
        """
        Delete a temporary file.

        Args:
            file_path: Path to the file to delete
        """
        try:
            if os.path.exists(file_path):
                os.remove(file_path)
                logger.debug(f"Temp file deleted: {file_path}")
        except Exception as e:
            logger.warning(f"Failed to delete temp file {file_path}: {e}")

    def validate_audio_file(self, file_path: str) -> bool:
        """
        Validate an audio file.

        Args:
            file_path: Path to the file to validate

        Returns:
            bool: True if the file is valid, False otherwise
        """
        try:
            if not os.path.exists(file_path):
                logger.error(f"File does not exist: {file_path}")
                return False

            if os.path.getsize(file_path) == 0:
                logger.error(f"File is empty: {file_path}")
                return False

            info = self.get_audio_info(file_path)

            if info['duration'] is None or info['duration'] <= 0:
                logger.error(f"Invalid audio duration: {file_path}")
                return False

            logger.info(f"File is valid: {file_path}")
            return True

        except Exception as e:
            logger.error(f"File validation error {file_path}: {e}")
            return False
```

### scripts/config_manager.py

```python
#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Configuration management module for the STT processor.

This module handles:
1. Loading configuration from JSON files
2. Managing environment variables
3. Validating provider configuration
4. Providing access to settings
"""

import json
import logging
import os
from pathlib import Path
from typing import Dict, Any

from dotenv import load_dotenv

load_dotenv()

logger = logging.getLogger(__name__)


class ConfigManager:
    """
    Manages configuration for the STT system.

    Supports loading configuration from multiple sources:
    - JSON files
    - Environment variables
    - Deep-merge with environment variables taking priority
    """

    def __init__(self) -> None:
        """Initialize the configuration manager."""
        self.default_config_path = self.get_default_config_path()

    def get_default_config_path(self) -> str:
        """
        Get the default path to config.json.

        Returns:
            str: Path to the configuration file
        """
        return "config.json"

    def load_config(self, config_path: str = None) -> Dict[str, Any]:
        """
        Load configuration from a JSON file and environment variables.

        Args:
            config_path: Path to the configuration file (optional)

        Returns:
            Dict[str, Any]: Merged configuration

        Raises:
            FileNotFoundError: If the configuration file is not found
            json.JSONDecodeError: If the configuration file is invalid JSON
        """
        json_config = {}
        if config_path is None:
            config_path = self.default_config_path

        try:
            if os.path.exists(config_path):
                with open(config_path, 'r', encoding='utf-8') as f:
                    json_config = json.load(f)
                logger.info(f"Configuration loaded from file: {config_path}")
            else:
                logger.warning(f"Configuration file not found: {config_path}")
        except json.JSONDecodeError as e:
            logger.error(f"Failed to parse JSON file {config_path}: {e}")
            raise
        except Exception as e:
            logger.error(f"Error loading configuration from {config_path}: {e}")
            raise

        env_config = self.load_from_env()
        merged_config = self.merge_configs(json_config, env_config)

        if not self.validate_config(merged_config):
            raise ValueError("Merged configuration is invalid")

        return merged_config

    def load_from_env(self) -> Dict[str, Any]:
        """
        Load configuration from environment variables.

        Returns:
            Dict[str, Any]: Configuration from environment variables
        """
        env_config = {
            "default_provider": os.getenv("STT_DEFAULT_PROVIDER"),
            "providers": {
                "yandex": {
                    "api_key": os.getenv("YANDEX_API_KEY"),
                    "folder_id": os.getenv("YANDEX_FOLDER_ID")
                }
            },
            "audio": {
                "temp_dir": os.getenv("STT_TEMP_DIR")
            }
        }

        env_config = self._remove_none_values(env_config)

        if env_config:
            logger.info("Configuration loaded from environment variables")

        return env_config

    def merge_configs(self, json_config: Dict[str, Any], env_config: Dict[str, Any]) -> Dict[str, Any]:
        """
        Merge configurations, with environment variables taking priority.

        Args:
            json_config: Configuration from JSON file
            env_config: Configuration from environment variables

        Returns:
            Dict[str, Any]: Merged configuration
        """
        merged = json_config.copy()

        def deep_merge(base: Dict[str, Any], override: Dict[str, Any]) -> Dict[str, Any]:
            result = base.copy()
            for key, value in override.items():
                if key in result and isinstance(result[key], dict) and isinstance(value, dict):
                    result[key] = deep_merge(result[key], value)
                elif value is not None:
                    result[key] = value
            return result

        merged = deep_merge(merged, env_config)

        logger.debug("Configurations merged (environment variables take priority)")
        return merged

    def validate_config(self, config: Dict[str, Any]) -> bool:
        """
        Validate required fields in the configuration.

        Args:
            config: Configuration to validate

        Returns:
            bool: True if the configuration is valid, False otherwise
        """
        if not isinstance(config, dict):
            logger.error("Configuration must be a dictionary")
            return False

        if "default_provider" not in config or not config["default_provider"]:
            logger.error("Missing or empty field: default_provider")
            return False

        default_provider = config["default_provider"]

        if "providers" not in config or not isinstance(config["providers"], dict):
            logger.error("Missing or invalid providers section")
            return False

        if default_provider not in config["providers"]:
            logger.error(f"No configuration found for provider: {default_provider}")
            return False

        provider_config = config["providers"][default_provider]

        if default_provider == "yandex":
            if not self._validate_yandex_config(provider_config):
                return False

        logger.info(f"Configuration valid for provider: {default_provider}")
        return True

    def _validate_yandex_config(self, config: Dict[str, Any]) -> bool:
        """
        Validate Yandex provider configuration.

        Args:
            config: Yandex provider configuration

        Returns:
            bool: True if the configuration is valid, False otherwise
        """
        required_fields = ["api_key", "folder_id"]

        for field in required_fields:
            if field not in config or not config[field]:
                logger.error(f"Missing or empty required Yandex field: {field}")
                return False

        return True

    def get_provider_config(self, config: Dict[str, Any], provider_name: str) -> Dict[str, Any]:
        """
        Get configuration for a specific provider.

        Args:
            config: Full configuration dictionary
            provider_name: Provider name

        Returns:
            Dict[str, Any]: Provider configuration

        Raises:
            KeyError: If the provider is not found in the configuration
        """
        if "providers" not in config:
            raise KeyError("Configuration has no providers section")

        if provider_name not in config["providers"]:
            raise KeyError(f"Provider '{provider_name}' not found in configuration")

        return config["providers"][provider_name]

    def create_temp_dir(self, config: Dict[str, Any]) -> str:
        """
        Create a temporary directory for audio files.

        Args:
            config: System configuration

        Returns:
            str: Path to the created temporary directory

        Raises:
            OSError: If the directory cannot be created
        """
        temp_dir = "./temp"  # default value

        if "audio" in config and "temp_dir" in config["audio"]:
            temp_dir = config["audio"]["temp_dir"]

        Path(temp_dir).mkdir(parents=True, exist_ok=True)

        logger.debug(f"Temporary directory created/verified: {temp_dir}")
        return temp_dir

    def _remove_none_values(self, d: Dict[str, Any]) -> Dict[str, Any]:
        """
        Recursively remove None values from a dictionary.

        Args:
            d: Dictionary to clean

        Returns:
            Dict[str, Any]: Cleaned dictionary
        """
        if not isinstance(d, dict):
            return d

        result = {}
        for key, value in d.items():
            if value is None:
                continue
            elif isinstance(value, dict):
                cleaned = self._remove_none_values(value)
                if cleaned:
                    result[key] = cleaned
            else:
                result[key] = value

        return result
```

### scripts/providers/__init__.py

```python
#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
STT providers package for speech recognition.

This package contains implementations of various speech recognition providers:
- Yandex SpeechKit
- Google Speech-to-Text (extensible)
- OpenAI Whisper (extensible)
- Custom providers (extensible)
"""

from .base_provider import BaseSTTProvider
from .yandex_speechkit import YandexSpeechKitProvider

__all__ = ['BaseSTTProvider', 'YandexSpeechKitProvider']
```

### scripts/providers/base_provider.py

```python
#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Abstract base class for STT providers.

This module defines the interface that all STT providers must implement:
- Speech recognition from audio files
- Configuration validation
- Supported formats listing
"""

from abc import ABC, abstractmethod
from typing import Dict, Any, List


class BaseSTTProvider(ABC):
    """
    Abstract base class for all STT providers.

    Defines the common interface that all concrete speech recognition
    providers must implement.
    """

    # Provider name — must be overridden in subclasses
    name: str = "base_provider"

    def __init__(self, config: Dict[str, Any]) -> None:
        """
        Initialize the provider with configuration.

        Args:
            config: Provider configuration dictionary
        """
        self.config = config

    def get_name(self) -> str:
        """
        Return the provider name.

        Returns:
            str: Provider name
        """
        return self.name

    @abstractmethod
    def recognize(self, audio_file_path: str, language: str = "ru-RU") -> str:
        """
        Recognize speech from an audio file.

        Args:
            audio_file_path: Path to the audio file
            language: Language code (default: "ru-RU")

        Returns:
            str: Recognized text

        Raises:
            NotImplementedError: Must be implemented in subclasses
        """
        pass

    @abstractmethod
    def get_supported_formats(self) -> List[str]:
        """
        Get the list of supported audio formats.

        Returns:
            List[str]: List of supported formats

        Raises:
            NotImplementedError: Must be implemented in subclasses
        """
        pass

    @abstractmethod
    def validate_config(self, config: Dict[str, Any]) -> bool:
        """
        Validate the provider configuration.

        Args:
            config: Configuration to validate

        Returns:
            bool: True if the configuration is valid, False otherwise

        Raises:
            NotImplementedError: Must be implemented in subclasses
        """
        pass

    @property
    def config(self) -> Dict[str, Any]:
        """
        Get the provider configuration.

        Returns:
            Dict[str, Any]: Provider configuration
        """
        return self._config

    @config.setter
    def config(self, value: Dict[str, Any]) -> None:
        """
        Set the provider configuration.

        Args:
            value: New configuration
        """
        self._config = value

    @property
    def provider_name(self) -> str:
        """
        Get the provider name (alias for name).

        Returns:
            str: Provider name
        """
        return self.name
```

### scripts/providers/yandex_speechkit.py

```python
#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Yandex SpeechKit provider for speech recognition.

This module implements integration with the Yandex SpeechKit API:
- Speech recognition via Yandex Cloud
- Multiple recognition model support
- API error handling
- Authentication management
"""

import os
import logging
import time
import json
from typing import Dict, Any, List, Tuple
from pathlib import Path

import requests
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry

from .base_provider import BaseSTTProvider
from audio_processor import AudioProcessor


logger = logging.getLogger(__name__)


class YandexSpeechKitProvider(BaseSTTProvider):
    """
    Yandex SpeechKit provider for speech recognition.

    Implements integration with the Yandex Cloud SpeechKit API
    for recognizing speech from audio files.
    """

    name = "yandex"

    API_URL = "https://stt.api.cloud.yandex.net/speech/v1/stt:recognize"

    SUPPORTED_FORMATS = ["ogg", "wav", "mp3", "m4a", "flac", "aac"]

    # Maximum file size (1 MB — Yandex SpeechKit v1 sync API limit)
    MAX_FILE_SIZE = 1 * 1024 * 1024

    REQUEST_TIMEOUT = 30

    def __init__(self, config: Dict[str, Any]) -> None:
        """
        Initialize the Yandex SpeechKit provider.

        Args:
            config: Configuration with api_key and folder_id

        Raises:
            ValueError: If the configuration is invalid
        """
        super().__init__(config)

        if not self.validate_config(config):
            raise ValueError("Invalid Yandex SpeechKit configuration")

        self.api_key = config.get('api_key')
        self.folder_id = config.get('folder_id')
        self.model = config.get('model', 'general')
        self.lang = config.get('lang', 'ru-RU')
        self.timeout = config.get('timeout', self.REQUEST_TIMEOUT)

        try:
            self.audio_processor = AudioProcessor()
        except RuntimeError as e:
            logger.error(f"AudioProcessor initialization error: {e}")
            raise

        self.session = self._create_session()

        logger.info(f"YandexSpeechKitProvider initialized with model: {self.model}")

    def _create_session(self) -> requests.Session:
        """
        Create an HTTP session with retry settings.

        Returns:
            requests.Session: Configured HTTP session
        """
        session = requests.Session()

        retry_strategy = Retry(
            total=3,
            status_forcelist=[429, 500, 502, 503, 504],
            allowed_methods=["HEAD", "GET", "POST"],
            backoff_factor=1
        )

        adapter = HTTPAdapter(max_retries=retry_strategy)
        session.mount("http://", adapter)
        session.mount("https://", adapter)

        return session

    def validate_config(self, config: Dict[str, Any]) -> bool:
        """
        Validate Yandex SpeechKit configuration.

        Args:
            config: Configuration to validate

        Returns:
            bool: True if the configuration is valid, False otherwise
        """
        required_fields = ['api_key', 'folder_id']

        for field in required_fields:
            if not config.get(field):
                logger.error(f"Missing required field: {field}")
                return False

        api_key = config['api_key']
        if not isinstance(api_key, str) or len(api_key) < 10:
            logger.error("Invalid API key format")
            return False

        folder_id = config['folder_id']
        if not isinstance(folder_id, str) or len(folder_id) < 1:
            logger.error("Invalid folder_id format")
            return False

        logger.info("Yandex SpeechKit configuration is valid")
        return True

    def get_supported_formats(self) -> List[str]:
        """
        Get formats supported by Yandex SpeechKit.

        Returns:
            List[str]: List of supported formats
        """
        return self.SUPPORTED_FORMATS.copy()

    def recognize(self, audio_file_path: str, language: str = "ru-RU") -> str:
        """
        Recognize speech via the Yandex SpeechKit API.

        Args:
            audio_file_path: Path to the audio file
            language: Language code (default: "ru-RU")

        Returns:
            str: Recognized text

        Raises:
            FileNotFoundError: If the audio file is not found
            ValueError: If the file format is not supported
            RuntimeError: If recognition fails
        """
        logger.info(f"Starting recognition: {audio_file_path}, language: {language}")

        if not os.path.exists(audio_file_path):
            raise FileNotFoundError(f"Audio file not found: {audio_file_path}")

        file_ext = Path(audio_file_path).suffix.lower().lstrip('.')
        if file_ext not in self.get_supported_formats():
            raise ValueError(f"File format '{file_ext}' is not supported. Supported: {self.get_supported_formats()}")

        try:
            audio_data, audio_format = self._prepare_audio(audio_file_path)

            if len(audio_data) > self.MAX_FILE_SIZE:
                raise ValueError(
                    f"Audio size ({len(audio_data)} bytes) exceeds Yandex SpeechKit v1 limit "
                    f"({self.MAX_FILE_SIZE} bytes). Use the async API for longer recordings."
                )

            response_data = self._make_request(audio_data, language, audio_format)
            recognized_text = self._parse_response(response_data)

            logger.info(f"Recognition complete, text length: {len(recognized_text)}")
            return recognized_text

        except Exception as e:
            logger.error(f"Recognition error: {e}")
            raise

    def _prepare_audio(self, audio_file_path: str) -> Tuple[bytes, str]:
        """
        Prepare audio data for the API request.

        OGG and MP3 are sent directly without conversion.
        All other formats are converted to OGG Opus via ffmpeg.

        Args:
            audio_file_path: Path to the audio file

        Returns:
            Tuple[bytes, str]: (audio data, Yandex API format string: 'oggopus' | 'mp3')

        Raises:
            RuntimeError: If audio preparation fails
        """
        logger.debug(f"Preparing audio: {audio_file_path}")

        file_ext = Path(audio_file_path).suffix.lower().lstrip('.')

        try:
            if file_ext == 'ogg':
                # OGG Opus from Telegram — send as-is
                logger.debug("OGG file, sending without conversion")
                with open(audio_file_path, 'rb') as f:
                    return f.read(), 'oggopus'

            if file_ext == 'mp3':
                # MP3 — send as-is
                logger.debug("MP3 file, sending without conversion")
                with open(audio_file_path, 'rb') as f:
                    return f.read(), 'mp3'

            # Other formats (wav, m4a, flac, aac, etc.) — convert to OGG Opus
            logger.debug(f"Converting {file_ext} → OGG Opus")
            temp_ogg_path = self.audio_processor.generate_temp_filename(audio_file_path, "ogg")
            try:
                ogg_path = self.audio_processor.convert_to_ogg_opus(audio_file_path, temp_ogg_path)
                with open(ogg_path, 'rb') as f:
                    audio_data = f.read()
                logger.debug(f"Conversion complete, size: {len(audio_data)} bytes")
                return audio_data, 'oggopus'
            finally:
                self.audio_processor.cleanup_temp_file(temp_ogg_path)

        except Exception as e:
            error_msg = f"Audio preparation error: {e}"
            logger.error(error_msg)
            raise RuntimeError(error_msg)

    def _make_request(self, audio_data: bytes, language: str, audio_format: str) -> Dict[str, Any]:
        """
        Send an HTTP request to the Yandex SpeechKit API.

        Args:
            audio_data: Audio data to recognize
            language: Language code
            audio_format: Audio format for the API ('oggopus' | 'mp3' | 'lpcm')

        Returns:
            Dict[str, Any]: API response

        Raises:
            RuntimeError: If the request fails
        """
        logger.debug(f"Sending API request, audio size: {len(audio_data)} bytes, format: {audio_format}")

        headers = {
            'Authorization': f'Api-Key {self.api_key}',
            'Content-Type': 'application/octet-stream'
        }

        params = {
            'lang': language,
            'folderId': self.folder_id,
            'model': self.model,
            'format': audio_format,
        }

        # LPCM (raw PCM without header) requires sample rate
        if audio_format == 'lpcm':
            params['sampleRateHertz'] = 48000

        try:
            start_time = time.time()

            response = self.session.post(
                self.API_URL,
                headers=headers,
                params=params,
                data=audio_data,
                timeout=self.timeout
            )

            request_duration = time.time() - start_time
            logger.debug(f"Request completed in {request_duration:.2f}s, status: {response.status_code}")

            if response.status_code == 200:
                try:
                    response_data = response.json()
                    logger.debug("API request successful")
                    return response_data
                except json.JSONDecodeError as e:
                    error_msg = f"Failed to parse API response JSON: {e}"
                    logger.error(error_msg)
                    raise RuntimeError(error_msg)

            self._handle_api_error(response)

        except requests.exceptions.Timeout:
            error_msg = "API request timed out"
            logger.error(error_msg)
            raise RuntimeError(error_msg)
        except requests.exceptions.ConnectionError:
            error_msg = "Failed to connect to the API"
            logger.error(error_msg)
            raise RuntimeError(error_msg)
        except requests.exceptions.RequestException as e:
            error_msg = f"HTTP request error: {e}"
            logger.error(error_msg)
            raise RuntimeError(error_msg)
        except Exception as e:
            error_msg = f"Unexpected error during API request: {e}"
            logger.error(error_msg)
            raise RuntimeError(error_msg)

    def _handle_api_error(self, response: requests.Response) -> None:
        """
        Handle an API error response.

        Args:
            response: HTTP response from the API

        Raises:
            RuntimeError: With error description
        """
        error_msg = f"API returned error: HTTP {response.status_code}"

        try:
            error_data = response.json()
            error_code = error_data.get('error_code', 'unknown')
            error_message = error_data.get('error_message', 'Unknown error')

            error_msg += f", code: {error_code}, message: {error_message}"

            if response.status_code == 401:
                error_msg += " (Check your API key)"
            elif response.status_code == 403:
                error_msg += " (Check folder access permissions)"
            elif response.status_code == 429:
                error_msg += " (Too many requests, please retry later)"
            elif response.status_code == 400:
                error_msg += " (Invalid request parameters)"

        except (json.JSONDecodeError, ValueError):
            error_msg += f", response: {response.text[:200]}"

        logger.error(error_msg)
        raise RuntimeError(error_msg)

    def _parse_response(self, response_data: Dict[str, Any]) -> str:
        """
        Parse the API response.

        Args:
            response_data: API response dictionary

        Returns:
            str: Recognized text

        Raises:
            RuntimeError: If the response format is invalid
        """
        logger.debug("Parsing API response")

        if not isinstance(response_data, dict):
            raise RuntimeError("Invalid API response format")

        if 'error_code' in response_data:
            error_code = response_data.get('error_code', 'unknown')
            error_message = response_data.get('error_message', 'Unknown error')
            error_msg = f"API returned error: {error_code} - {error_message}"
            logger.error(error_msg)
            raise RuntimeError(error_msg)

        result = response_data.get('result', '')

        if not isinstance(result, str):
            error_msg = f"Invalid result format in API response: {type(result)}"
            logger.error(error_msg)
            raise RuntimeError(error_msg)

        logger.debug(f"Text extracted successfully, length: {len(result)}")
        return result.strip()

    def __del__(self) -> None:
        """Clean up resources when the object is deleted."""
        try:
            if hasattr(self, 'session'):
                self.session.close()
                logger.debug("HTTP session closed")
        except Exception as e:
            logger.warning(f"Error closing HTTP session: {e}")
```

### scripts/stt_processor.py

```python
#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Main Speech-to-Text processing module for audio files from OpenClaw.

OpenClaw provides file paths in the format:
/home/user_folder/.openclaw/media/inbound/file_1---9a53bac2-0392-41e7-8300-1c08e8eec027.ogg
"""

import sys
import time
import argparse
import logging
from pathlib import Path
from typing import Dict, Any, List

from config_manager import ConfigManager
from providers import YandexSpeechKitProvider


logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class STTProcessor:
    """Processes an audio file from OpenClaw and returns the recognized text."""

    def __init__(self, config_path: str = None) -> None:
        logger.info("Initializing STTProcessor")

        try:
            self.config_manager = ConfigManager()
            self.config = self.config_manager.load_config(config_path)
            self.temp_dir = self.config_manager.create_temp_dir(self.config)

            default_provider = self.config.get('default_provider', 'yandex')
            self.current_provider = self._get_provider(default_provider)

            logger.info(f"STTProcessor initialized, provider: {default_provider}")

        except Exception as e:
            raise RuntimeError(f"Failed to initialize STTProcessor: {e}")

    def process_voice_message(self, file_path: str, language: str = None, provider_name: str = None) -> str:
        """
        Recognize speech from an audio file.

        Args:
            file_path: Path to the audio file from OpenClaw
            language: Language code (defaults to config value)
            provider_name: Provider name (defaults to config value)

        Returns:
            str: Recognized text

        Raises:
            FileNotFoundError: If the file is not found
            ValueError: If the file is invalid
            RuntimeError: If recognition fails
        """
        start_time = time.time()
        logger.info(f"Starting processing: {file_path}")

        # File validation
        path = Path(file_path)
        if not path.is_file():
            raise FileNotFoundError(f"Audio file not found or inaccessible: {file_path}")

        file_size = path.stat().st_size
        if file_size == 0:
            raise ValueError("File is empty")
        if file_size > 50 * 1024 * 1024:
            raise ValueError(f"File too large ({file_size} bytes), maximum is 50 MB")

        logger.info(f"File: {path.name} ({file_size} bytes)")

        # Resolve provider and language
        provider = self._get_provider(provider_name) if provider_name else self.current_provider
        if language is None:
            language = self.config.get('default_language', 'ru-RU')

        logger.info(f"Provider: {provider.get_name()}, language: {language}")

        # Recognize speech
        recognized_text = provider.recognize(file_path, language)

        logger.info(f"Processing completed in {time.time() - start_time:.2f} seconds")
        return recognized_text

    def _get_provider(self, provider_name: str = None) -> Any:
        if provider_name is None:
            provider_name = self.config.get('default_provider', 'yandex')

        try:
            provider_config = self.config_manager.get_provider_config(self.config, provider_name)

            if provider_name == 'yandex':
                return YandexSpeechKitProvider(provider_config)

            raise ValueError(f"Unknown provider: {provider_name}")

        except Exception as e:
            raise ValueError(f"Failed to initialize provider {provider_name}: {e}")

    def get_available_providers(self) -> List[str]:
        return list(self.config.get('providers', {}).keys())

    def get_config_info(self) -> Dict[str, Any]:
        return {
            'default_provider': self.config.get('default_provider'),
            'default_language': self.config.get('default_language', 'ru-RU'),
            'available_providers': self.get_available_providers(),
            'temp_dir': self.temp_dir,
            'current_provider': self.current_provider.get_name()
        }


def main() -> None:
    """CLI interface for running the STT processor from the command line."""
    parser = argparse.ArgumentParser(description='STT Processor - speech recognition from audio files')
    parser.add_argument('--file', '-f', required=True, help='Path to the audio file')
    parser.add_argument('--language', '-l', default='ru-RU', help='Language code (default: ru-RU)')
    parser.add_argument('--provider', '-p', help='STT provider name')
    parser.add_argument('--config', '-c', help='Path to the configuration file')
    parser.add_argument('--verbose', '-v', action='store_true', help='Enable verbose logging')

    args = parser.parse_args()

    if args.verbose:
        logging.getLogger().setLevel(logging.DEBUG)

    try:
        processor = STTProcessor(args.config)

        config_info = processor.get_config_info()
        print(f"Provider: {config_info['default_provider']}, language: {config_info['default_language']}")

        recognized_text = processor.process_voice_message(args.file, args.language, args.provider)
        print(f"Result: {recognized_text}")

    except Exception as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
```

