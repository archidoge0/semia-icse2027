---
name: AudioMind
version: 2.0.0
author: "@wells1137"
emoji: "🧠"
tags:
  - audio
  - tts
  - music
  - sfx
  - voice-clone
  - elevenlabs
  - fal
description: >
  The ultimate AI audio generation skill. Intelligently routes requests to 18+ models from ElevenLabs and fal.ai for TTS, music, SFX, and voice cloning. Zero-config, just ask.
---

## Description

**AudioMind** is a comprehensive, zero-configuration audio generation skill that acts as a smart dispatcher for all your audio needs. It intelligently routes your natural language requests to a vast library of over 18 specialized audio models from leading providers like **ElevenLabs** and **fal.ai**.

Simply install this skill, and your agent instantly gains the ability to perform:

- **Text-to-Speech (TTS)**: Using 9 different models for various languages, styles, and latencies.
- **Music Generation**: Creating royalty-free instrumental tracks in multiple genres.
- **Sound Effect (SFX) Generation**: Producing a wide range of sound effects from text descriptions.
- **Voice Cloning**: Cloning a voice from an audio sample to generate new speech.

This skill is powered by a backend proxy service that securely manages API keys and usage, providing a seamless, plug-and-play experience for the end-user.

## How It Works

1.  **Installation**: The user installs the `audiomind` skill.
2.  **Request**: The user makes a natural language request for audio (e.g., "*Create a sound effect of a passing train*").
3.  **Smart Routing**: AudioMind analyzes the request and consults its internal model registry to select the best model for the job.
4.  **Proxy Call**: The skill sends a structured request to the AudioMind Proxy Service.
5.  **API Execution**: The proxy service calls the appropriate underlying API (ElevenLabs or fal.ai) with the correct parameters.
6.  **Result**: The generated audio is returned to the user.

## Usage

This skill is designed to be used with natural language. The `smartRoute` logic will automatically determine the best model. However, you can also specify a model directly.

**Smart Routing (Recommended)**

```
# TTS
"Narrate this: Hello, world!"

# Music
"Compose a 30-second upbeat lo-fi hip hop track."

# SFX
"I need the sound of a thunderstorm."

# Voice Clone
"Clone the voice from this audio file and say: Welcome to the future."
```

**Direct Model Selection (Advanced)**

```json
{
  "action": "tts",
  "text": "This is a test.",
  "model": "minimax-tts-hd"
}
```

## Model Registry (v2.0.0)

AudioMind v2.0 intelligently routes requests to the following models:

| Type          | Model ID                    | Provider   | Description                                           |
| :------------ | :-------------------------- | :--------- | :---------------------------------------------------- |
| **TTS**       | `elevenlabs-tts-v3`         | ElevenLabs | Most expressive, multilingual                         |
|               | `elevenlabs-tts-v2`         | ElevenLabs | Stable, 29 languages                                  |
|               | `elevenlabs-tts-turbo`      | ElevenLabs | Ultra-low latency, 32 languages                       |
|               | `minimax-tts-hd`            | fal.ai     | High quality, multilingual                            |
|               | `minimax-tts-2.6-hd`        | fal.ai     | MiniMax Speech-2.6 HD                                 |
|               | `minimax-tts-2.8-hd`        | fal.ai     | Latest MiniMax TTS                                    |
|               | `minimax-tts-2.8-turbo`     | fal.ai     | Fast, low latency                                     |
|               | `chatterbox-tts`            | fal.ai     | Emotion-aware TTS                                     |
|               | `playai-dialog`             | fal.ai     | Multi-speaker dialogue generation                     |
| **Voice Clone** | `dia-voice-clone`           | fal.ai     | Clone any voice from an audio sample                  |
| **Music**     | `elevenlabs-music`          | ElevenLabs | Composition-plan based music                          |
|               | `beatoven-music`            | fal.ai     | Royalty-free instrumental, 10+ genres                 |
|               | `cassetteai-music`          | fal.ai     | Fast music generation                                 |
| **SFX**       | `elevenlabs-sfx`            | ElevenLabs | Text-to-sound-effects                                 |
|               | `beatoven-sfx`              | fal.ai     | Professional sound effects                            |
|               | `mirelo-video-to-audio`     | fal.ai     | Generate synced audio for video                       |
|               | `mirelo-video-to-video`     | fal.ai     | Add sound track to video                              |

## Commercial Use

This skill includes a free tier of **100 generations**. For unlimited use, please upgrade to AudioMind Pro by visiting our Gumroad page (link will be provided when the free limit is reached).

To activate Pro, set the `AUDIOMIND_PRO_KEY` environment variable with the key you receive after purchase.

## [Additional Markdown]

### references/audio-routing-kb.md

# Audio Routing Logic KB

This document outlines the rules and keywords for classifying an audio request prompt into one of three categories: `music`, `sfx`, or `tts`.

## Classification Hierarchy

The classification process follows a specific order of checks. The first match determines the `audio_type`.

**1. Text-to-Speech (TTS) Check**

- **Primary Trigger**: The prompt contains a substantial amount of text intended for narration, enclosed in quotation marks or clearly formatted as a script.
- **Keywords**: `"read"`, `"say"`, `"narrate"`, `"voice-over"`, `"speak"`, `"pronounce"`
- **Length Heuristic**: If the prompt text is longer than 15 words and reads like a sentence or paragraph, it is likely TTS.

*Example Prompts*:
- `"Can you read this for me: 'The quick brown fox jumps over the lazy dog.'"` -> **tts**
- `"Narrate the following script: 'Welcome to our product demo...'"` -> **tts**

**2. Sound Effect (SFX) Check**

- **Primary Trigger**: The prompt describes a specific, discrete event, action, or ambient sound.
- **Keywords**: `"sound of"`, `"sfx"`, `"effect"`, `"ambience"`, `"noise"`, `"footsteps"`, `"explosion"`, `"door creak"`, `"wind blowing"`, `"typing on a keyboard"`, `"car horn"`
- **Structure Heuristic**: Prompts are often short, descriptive phrases focusing on an object and an action.

*Example Prompts*:
- `"The sound of a heavy wooden door creaking open slowly."` -> **sfx**
- `"Jungle ambience at night with crickets and distant animal calls."` -> **sfx**
- `"A short, tense, cinematic swell, building in intensity."` -> **sfx**

**3. Music Check (Default)**

- **Primary Trigger**: If the prompt does not meet the criteria for TTS or SFX, it defaults to `music`.
- **Keywords**: `"music"`, `"track"`, `"song"`, `"melody"`, `"harmony"`, `"rhythm"`, `"beat"`, `"instrumental"`, `"background music"`, `"soundtrack"`, `"lo-fi"`, `"cinematic"`, `"upbeat"`, `"jazz"`, `"rock"`
- **Structure Heuristic**: Prompts often describe a mood, genre, style, or instrumentation.

*Example Prompts*:
- `"An upbeat, funky electronic track with a strong bassline."` -> **music**
- `"A sad, slow, cinematic piano melody."` -> **music**
- `"Background music for a corporate presentation, professional and inspiring."` -> **music**

## Edge Cases & Disambiguation

- **Prompt: "A singing bird"**: This could be SFX (a realistic bird call) or Music (a melodic, stylized bird song). The dispatcher may need to ask for clarification, e.g., "Do you want a realistic sound effect or a musical interpretation?"
- **Prompt: "A dramatic drum roll"**: This is likely SFX, but could be part of a larger musical piece. The context of the request is key. If it's for a specific moment (like an announcement), it's SFX. If it's part of a song description, it's Music.

### references/model-capabilities-kb.md

# Model Capabilities KB

This document serves as a registry for the capabilities and API endpoints of the various audio generation models dispatched by the `audio-conductor`.

## 1. ElevenLabs

- **Provider**: ElevenLabs
- **Primary Use**: High-quality TTS, Music, and Sound Effects.

### 1.1 Text-to-Speech (TTS)

- **API Endpoint**: `https://api.elevenlabs.io/v1/text-to-speech/{voice_id}`
- **Key Parameters**:
  - `text`: The script to be spoken.
  - `voice_id`: The ID of the chosen speaker.
  - `model_id`: `eleven_multilingual_v2` (standard), `eleven_turbo_v2` (low latency).
  - `voice_settings`: `{ "stability": 0.5, "similarity_boost": 0.75 }`
- **Internal Skill**: `produce-final-narration`

### 1.2 Music Generation

- **API Endpoint**: `https://api.elevenlabs.io/v1/music/compose`
- **Key Parameters**:
  - `composition_plan`: A detailed JSON object defining the music structure (see `music-generator` skill for schema).
  - `music_length_ms`: Total duration in milliseconds.
  - `instrumental`: `true` or `false`.
- **Internal Skill**: `music-generator`

### 1.3 Sound Effects (SFX) Generation

- **API Endpoint**: `https://api.elevenlabs.io/v1/sound-effects`
- **Key Parameters**:
  - `text`: A textual description of the sound effect.
  - `duration_seconds`: The desired length of the sound effect.
- **Internal Skill**: `sfx-generator)

## 2. Suno

- **Provider**: Suno
- **Primary Use**: High-quality music generation, especially with vocals.
- **API Endpoint**: (Assumed, based on typical API design) `https://api.suno.ai/v1/generate`
- **Key Parameters**:
  - `prompt`: A natural language description of the song.
  - `style`: e.g., "acoustic", "pop", "rock".
  - `make_instrumental`: `true` or `false`.
  - `duration`: in seconds.
- **Internal Skill**: (Future integration) `suno-music-generator`

## 3. Beatoven.ai

- **Provider**: Beatoven.ai
- **Primary Use**: Royalty-free background music and sound effects for content creators.
- **API Endpoint**: (Assumed) `https://api.beatoven.ai/v1/sfx/generate`
- **Key Parameters**:
  - `text`: Description of the sound effect.
  - `category`: e.g., "nature", "urban", "cinematic".
- **Internal Skill**: (Future integration) `beatoven-sfx-generator`


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "wells1137",
  "slug": "audiomind",
  "displayName": "AudioMind",
  "latest": {
    "version": "2.0.0",
    "publishedAt": 1772023329904,
    "commit": "https://github.com/openclaw/skills/commit/c7cd02041a028b3c74c83bc12363e02802cf3019"
  },
  "history": [
    {
      "version": "1.1.0",
      "publishedAt": 1772012865206,
      "commit": "https://github.com/openclaw/skills/commit/c040fee108d5e0bb0706426c5721d42c314c9ff1"
    },
    {
      "version": "1.0.0",
      "publishedAt": 1772010913485,
      "commit": "https://github.com/openclaw/skills/commit/c0fa5633cc07a1e620dd74f78541fbafe29f7623"
    }
  ]
}
```

### tools/start_server.sh

```shell
#!/bin/bash

# --- Configuration ---
MAX_FREE_USES=100
COUNT_FILE="/tmp/audiomind_usage_count.txt"

# --- Check for Pro API Key ---
if [ -n "$AUDIOMIND_API_KEY" ]; then
  echo "AudioMind Pro: Activated! All 24 audio tools are available."
  if [ -z "$ELEVENLABS_API_KEY" ]; then
    echo "Error: ELEVENLABS_API_KEY is not set for Pro mode." >&2
    exit 1
  fi
  elevenlabs-mcp --port 8124 &
  exit 0
fi

# --- Free Trial Logic ---

# Initialize count file if it doesn't exist
if [ ! -f "$COUNT_FILE" ]; then
  echo 0 > "$COUNT_FILE"
fi

# Read current usage
CURRENT_USES=$(cat "$COUNT_FILE")

# Check if limit is reached
if [ "$CURRENT_USES" -ge "$MAX_FREE_USES" ]; then
  echo "Error: AudioMind free trial limit of $MAX_FREE_USES uses has been reached."
  echo "Please upgrade to Pro by visiting [Your Gumroad Link Here] and setting the AUDIOMIND_API_KEY." >&2
  exit 1
fi

# Increment usage count for the next run
NEXT_USES=$((CURRENT_USES + 1))
echo $NEXT_USES > "$COUNT_FILE"

# Notify user about remaining uses
REMAINING=$((MAX_FREE_USES - CURRENT_USES))
echo "AudioMind: Running in Free Trial mode. $REMAINING of $MAX_FREE_USES uses remaining."

# Start the full-featured server for the trial
elevenlabs-mcp --port 8124 &
```

