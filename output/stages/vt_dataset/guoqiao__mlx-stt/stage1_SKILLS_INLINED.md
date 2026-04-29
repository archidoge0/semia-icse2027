---
name: mlx-stt
description: Speech-To-Text with MLX (Apple Silicon) and opensource models (default GLM-ASR-Nano-2512) locally.
version: 1.0.7
author: guoqiao
metadata: {"openclaw":{"always":true,"emoji":"🦞","homepage":"https://github.com/guoqiao/skills/blob/main/mlx-stt/mlx-stt/SKILL.md","os":["darwin"],"requires":{"bins":["brew"]}}}
triggers:
- "/mlx-stt <audio>"
- "STT ..."
- "ASR ..."
- "Transcribe ..."
- "Convert audio to text ..."
---

# MLX STT

Speech-To-Text/ASR/Transcribe with MLX (Apple Silicon) and opensource models (default GLM-ASR-Nano-2512) locally.

Free and Accurate. No api key required. No server required.

## Requirements

- `mlx`: macOS with Apple Silicon
- `brew`: used to install deps if not available

## Installation

```bash
bash ${baseDir}/install.sh
```
This script will use `brew` to install these cli tools if not available:
- `ffmpeg`: convert audio format when needed
- `uv`: install python package and run python script
- `mlx_audio`: do the real job

## Usage

To transcribe an audio file, run this script:

```bash
bash  ${baseDir}/mlx-stt.sh <audio_file_path>
```

- First run could be a little slow, since it will need to download model.
- The transcript result will be printed to stdout.

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "guoqiao",
  "slug": "mlx-stt",
  "displayName": "MLX STT",
  "latest": {
    "version": "1.0.7",
    "publishedAt": 1770686109778,
    "commit": "https://github.com/openclaw/skills/commit/4ddd662ebe44aca4991da70fcaf8df2b6e762228"
  },
  "history": [
    {
      "version": "1.0.6",
      "publishedAt": 1770462332671,
      "commit": "https://github.com/openclaw/skills/commit/3a0ac08300320438583afcf7bd2f11921f1318c0"
    },
    {
      "version": "1.0.5",
      "publishedAt": 1770186070036,
      "commit": "https://github.com/clawdbot/skills/commit/7363165d3c02da6b02ad0f2d545c714f1014e35e"
    },
    {
      "version": "1.0.4",
      "publishedAt": 1770075648517,
      "commit": "https://github.com/clawdbot/skills/commit/cb613748fecd3ca4e2af0f66dd95d34c73fd8cb8"
    },
    {
      "version": "1.0.3",
      "publishedAt": 1770075107050,
      "commit": "https://github.com/clawdbot/skills/commit/1d86ec66b6986effe2d3507628ff6ad665023133"
    },
    {
      "version": "1.0.2",
      "publishedAt": 1769929551979,
      "commit": "https://github.com/clawdbot/skills/commit/8c80c4ef0b864ed8845d3bef455189e7f24b36bc"
    }
  ]
}
```

### install.sh

```shell
#!/bin/bash

command -v ffmpeg || brew install ffmpeg
command -v uv || brew install uv
uv tool install --force mlx-audio --prerelease=allow
```

### mlx-stt.sh

```shell
#!/bin/bash

set -ueo pipefail

audio=${1:-"~/Music/audio.mp3"}
model=mlx-community/GLM-ASR-Nano-2512-8bit

tmpdir="$(mktemp -d)"
audio_wav="${tmpdir}/audio.wav"
ffmpeg -y -loglevel error -i "${audio}" -ar 16000 -ac 1 -c:a pcm_s16le "${audio_wav}"

mlx_audio.stt.generate \
  --model "${model}" \
  --audio "${audio_wav}" \
  --output-path "${tmpdir}/out" > /dev/null 2>&1

find "${tmpdir}" -type f -name "*.txt" -exec cat {} \;
rm -rf "${tmpdir}"
```

