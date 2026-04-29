---
name: mlx-audio-server
description: Local 24x7 OpenAI-compatible API server for STT/TTS, powered by MLX on your Mac.
metadata: {"openclaw":{"always":true,"emoji":"🦞","homepage":"https://github.com/guoqiao/skills/blob/main/mlx-audio-server/mlx-audio-server/SKILL.md","os":["darwin"],"requires":{"bins":["brew"]}}}
---

# MLX Audio Server

Local 24x7 OpenAI-compatible API server for STT/TTS, powered by MLX on your Mac.

[mlx-audio](https://github.com/Blaizzy/mlx-audio): The best audio processing library built on Apple's MLX framework, providing fast and efficient text-to-speech (TTS), speech-to-text (STT), and speech-to-speech (STS) on Apple Silicon.

[guoqiao/tap/mlx-audio-server](https://github.com/guoqiao/homebrew-tap/blob/main/Formula/mlx-audio-server.rb): Homebrew Formula to install `mlx-audio` with `brew`, and run `mlx_audio.server` as a LaunchAgent service on macOS.

## Requirements

- `mlx`: macOS with Apple Silicon
- `brew`: used to install deps if not available

## Installation

```bash
bash ${baseDir}/install.sh
```
This script will:
- install ffmpeg/jq with brew if missing.
- install homebrew formula `mlx-audio-server` from `guoqiao/tap`
- start brew service for `mlx-audio-server`

## Usage

STT/Speech-To-Text(default model: **mlx-community/glm-asr-nano-2512-8bit**):
```bash
# input will be converted to wav with ffmpeg, if not yet.
# output will be transcript text only.
bash ${baseDir}/run_stt.sh <audio_or_video_path>
```

TTS/Text-To-Speech(default model: **mlx-community/Qwen3-TTS-12Hz-1.7B-VoiceDesign-bf16**):
```bash
# audio will be saved into a tmp dir, with default name `speech.wav`, and print to stdout.
bash ${baseDir}/run_tts.sh "Hello, Human!"
# or you can specify a output dir
bash ${baseDir}/run_tts.sh "Hello, Human!" ./output
# output will be audio path only.
```
You can use both scripts directly, or as example/reference.

## [Additional Markdown]

### README.md

# Homebrew Formula mlx-audio-server

[mlx-audio](https://github.com/Blaizzy/mlx-audio) is an audio processing library built on Apple's MLX framework for text-to-speech (TTS), speech-to-text (STT), and speech-to-speech (STS) on Apple Silicon.

Currently, it is a python package with a few cli tools such as `mlx_audio.server`. It's dependencies for server is not working properly (yet), and has no builtin support to run it as system service in background.

This Homebrew Formula re-packages it for homebrew with missing deps, and the main focus is to add LaunchAgent service support for the `mlx_audio.server` on macOS, so you can use it as an 24x7 local OpenAI-compatible API server.

## Installation

Tap and install:

```bash
# install the formula with cli tools, not only server
brew install --HEAD guoqiao/tap/mlx-audio-server

# start the mlx-audio.server as a LaunchAgent service
brew services start mlx-audio-server

# verify
curl -Ss http://localhost:8899/v1/models
```

## Usage
Here are examples to use `GLM-ASR-Nano-2512` model for STT with different ways:

with curl:
```
bash stt_glmasr.sh  path/to/audio
```

with openai python sdk:
```
uv run openai_api_transcribe.py path/to/audio
```

with Spokenly iOS/macOS app, as OpenAI Compatible API:
```
URL: http://<IP>:8899
Model: mlx-community/glm-asr-nano-2512-8bit
API KEY: <blank>
```
NOTE: `/v1` is not needed in URL here.


## About

This is a Homebrew tap for the mlx-audio Python package, providing fast and efficient audio processing on Apple Silicon using MLX framework.

For more information, visit the [mlx-audio repository](https://github.com/Blaizzy/mlx-audio).


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "guoqiao",
  "slug": "mlx-audio-server",
  "displayName": "MLX Audio Server",
  "latest": {
    "version": "0.2.2",
    "publishedAt": 1770693372987,
    "commit": "https://github.com/openclaw/skills/commit/fb6a8f95c903e6bd5687d9352ed72e2ffcfc6f92"
  },
  "history": [
    {
      "version": "0.2.1",
      "publishedAt": 1770461306322,
      "commit": "https://github.com/openclaw/skills/commit/abcf25582cfc0ac3b16b472e369ffb1400a9eae4"
    },
    {
      "version": "0.1.4",
      "publishedAt": 1770318884387,
      "commit": "https://github.com/clawdbot/skills/commit/3f2bf58e83a1426fe197cb0659e28427098de09c"
    },
    {
      "version": "0.1.3",
      "publishedAt": 1770262796198,
      "commit": "https://github.com/clawdbot/skills/commit/326af0be7a614d5c0f40780893ea9e0f7549db4d"
    },
    {
      "version": "0.1.1",
      "publishedAt": 1770175666608,
      "commit": "https://github.com/clawdbot/skills/commit/efefc4a693699533909e5a48a29de38dc5e153d9"
    }
  ]
}
```

### install.sh

```shell
#!/bin/bash

set -ueo pipefail

brew update

# use brew to install deps if not exists
command -v ffmpeg || brew install ffmpeg
command -v jq || brew install jq

# install formula from tap:
# https://github.com/guoqiao/homebrew-tap/blob/main/Formula/mlx-audio-server.rb
brew install guoqiao/tap/mlx-audio-server || true

# (re)start brew service
brew services restart mlx-audio-server || true

sleep 3

# verify server/api is running
curl -Ss http://localhost:8899/v1/models | jq
```

### run_stt.sh

```shell
#!/usr/bin/env bash

set -ueo pipefail

audio=${1:-audio.mp3}
model=${2:-"mlx-community/glm-asr-nano-2512-8bit"}

# if audio is not wav, convert to wav
audio_ext="${audio##*.}"
if [[ "${audio_ext,,}" != "wav" ]]; then
  tmpdir=$(mktemp -d)
  audio_wav="${tmpdir}/audio.wav"
  ffmpeg -y -loglevel error -i "${audio}" -vn -ac 1 -ar 16000 -af loudnorm -c:a pcm_s16le "${audio_wav}"
  audio="${audio_wav}"
fi

port=${MLX_AUDIO_SERVER_PORT:-8899}
curl -sS -X POST http://localhost:${port}/v1/audio/transcriptions \
  -F "file=@${audio}" \
  -F "model=${model}" \
  | jq -r '.text'  # keep output clean, just transcript text
```

### run_tts.sh

```shell
#!/bin/bash

set -ueo pipefail

text=${1:-"The quick brown fox jumps over the lazy dog"}

outdir=${2:-"$(mktemp -d)"}
mkdir -p "${outdir}"
fmt=${3:-"wav"}
output="${outdir}/speech.${fmt}"

# customize these on demand
instruct="AI talking to a human"
gender="female"
voice="af_heart"

# models: https://github.com/Blaizzy/mlx-audio?tab=readme-ov-file#text-to-speech-tts
model=mlx-community/Qwen3-TTS-12Hz-1.7B-VoiceDesign-bf16
port=${MLX_AUDIO_SERVER_PORT:-8899}

data=$(cat <<EOF
{
"instruct": "${instruct}",
"voice": "${voice}",
"gender": "${gender}",
"response_format": "${fmt}",
"model": "${model}",
"input": "${text}"
}
EOF
)

# echo "${data}"

curl -sS -X POST http://localhost:${port}/v1/audio/speech \
  -H "Content-Type: application/json" \
  -d "${data}" --output "${output}"

# keep output clean, just audio path
echo "${output}"
```

