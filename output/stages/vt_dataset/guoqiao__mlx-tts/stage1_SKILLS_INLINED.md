---
name: mlx-tts
description: Text-To-Speech with MLX (Apple Silicon) and opensource models (default QWen3-TTS) locally.
author: guoqiao
metadata: {"openclaw":{"always":true,"emoji":"🦞","homepage":"https://clawhub.ai/guoqiao/mlx-tts","os":["darwin"],"requires":{"bins":["brew"]}}}
triggers:
- "/mlx-tts <text>"
- "TTS ..."
- "Convert text to audio ..."
- "Say <text>"
- "Reply with voice message ..."
---

# MLX TTS

Text-To-Speech with MLX (Apple Silicon) and open-source models (default QWen3-TTS) locally.

Free and Fast. No API key required. No server required.

## Requirements

- `mlx`: macOS with Apple Silicon
- `brew`: used to install deps if not available

## Installation

```bash
bash ${baseDir}/install.sh
```
This script will use `brew` to install these CLI tools if not available:
- `uv`: install python package and run python script
- `mlx_audio`: do the real job

## Usage

To generate audio from text, run this script:

```bash
bash ${baseDir}/mlx-tts.sh "<text>"
```

### Agent Instructions

1. **Run the script**: Pass the text to be spoken as an argument.
2. **Handle Output**: The script will output a path to a audio file.
Use the `message` tool to send the audio file to the user as an voice message:
```json
{
   "action": "send",
   "filePath": "<filepath>"
}
```

Example:
User: "Say hello world"
Agent:
1. Runs `bash path/to/mlx-tts.sh "hello world"`
2. Receives output: `/tmp/folder/audio.ogg`
3. Calls `message(action="send", filePath="/tmp/folder/audio.ogg", ...)`

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "guoqiao",
  "slug": "mlx-tts",
  "displayName": "MLX TTS",
  "latest": {
    "version": "0.0.3",
    "publishedAt": 1770691606812,
    "commit": "https://github.com/openclaw/skills/commit/b1839290499fd315b99b6171be8862615527e1ad"
  },
  "history": [
    {
      "version": "0.0.2",
      "publishedAt": 1770686602594,
      "commit": "https://github.com/openclaw/skills/commit/cbf894ff6005635c7f0911ff39dfcc84fc58c5cc"
    }
  ]
}
```

### install.sh

```shell
#!/bin/bash

command -v ffmpeg || brew install ffmpeg
command -v uv || brew install uv
uv tool install --force "mlx-audio" --prerelease=allow
```

### mlx-tts.sh

```shell
#!/bin/bash

text=${1:-"Hello, Human!"}
model=mlx-community/Qwen3-TTS-12Hz-1.7B-VoiceDesign-bf16
outdir="$(mktemp -d)"
mlx_audio.tts.generate \
  --instruct="Be nice" \
  --output_path="${outdir}" \
  --file_prefix="audio" \
  --audio_format="wav" \
  --model=${model} \
  --text="${text}" >/dev/null 2>&1

ffmpeg -y -loglevel error -i "${outdir}/audio_000.wav" -vn -acodec libopus -b:a 32k "${outdir}/audio.ogg"
echo "${outdir}/audio.ogg"
```

