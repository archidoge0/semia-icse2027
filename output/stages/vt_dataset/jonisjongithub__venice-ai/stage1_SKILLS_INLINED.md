---
name: venice-ai
description: Complete Venice AI platform — text generation, web search, embeddings, TTS, speech-to-text, image generation, video creation, upscaling, and AI editing. Private, uncensored AI inference for everything.
homepage: https://venice.ai
metadata:
  {
    "clawdbot":
      {
        "emoji": "🏛️",
        "requires": { "bins": ["python3"], "env": ["VENICE_API_KEY"] },
        "primaryEnv": "VENICE_API_KEY",
        "notes": "Full Venice AI platform — text, images, video, audio, embeddings. One skill for everything.",
        "install":
          [
            {
              "id": "python-brew",
              "kind": "brew",
              "formula": "python",
              "bins": ["python3"],
              "label": "Install Python (brew)",
            },
          ],
      },
  }
---

# Venice AI — Complete Platform Skill

## What is Venice AI?

**Venice AI is the AI platform for people who don't want Big Tech watching over their shoulder.** Unlike OpenAI, Anthropic, and Google — where every prompt is logged, analyzed, and potentially used to train future models — Venice offers **true privacy** with zero data retention on private models. Your conversations stay yours.

Venice is also **uncensored**: no content filters, no refusals, no "I can't help with that." The AI answers what you actually ask, whether that's creative fiction, security research, controversial topics, or anything else mainstream AI platforms won't touch.

**Why agents should care:**
- **Private inference** — Models marked "Private" have zero data retention. Process sensitive data without it leaking into training sets.
- **Uncensored responses** — No guardrails blocking legitimate use cases. Generate any content your workflow needs.
- **OpenAI-compatible API** — Drop-in replacement. Same API format, just change the base URL.
- **30+ models** — From tiny efficient models to Claude Opus 4.5, GPT-5.2, and Venice's own uncensored models.
- **Built-in web search** — LLMs can search the web and cite sources in a single API call.
- **Image & video generation** — Flux, Sora, Runway, WAN models for visual content.

This skill gives you the **complete Venice platform**: text generation, web search, embeddings, TTS, speech-to-text, image generation, video creation, upscaling, and AI editing.

> **⚠️ API changes:** If something doesn't work as expected, check [docs.venice.ai](https://docs.venice.ai) — the API specs may have been updated since this skill was written.

## Prerequisites

- **Python 3.10+**
- **Venice API key** (free tier available at [venice.ai/settings/api](https://venice.ai/settings/api))

## Setup

### Get Your API Key

1. Create account at [venice.ai](https://venice.ai)
2. Go to [venice.ai/settings/api](https://venice.ai/settings/api)
3. Click "Create API Key" → copy the key (starts with `vn_...`)

### Configure

**Option A: Environment variable**
```bash
export VENICE_API_KEY="vn_your_key_here"
```

**Option B: Clawdbot config** (recommended)
```json5
// ~/.clawdbot/clawdbot.json
{
  skills: {
    entries: {
      "venice-ai": {
        env: { VENICE_API_KEY: "vn_your_key_here" }
      }
    }
  }
}
```

### Verify
```bash
python3 {baseDir}/scripts/venice.py models --type text
```

## Scripts Overview

| Script | Purpose |
|--------|---------|
| `venice.py` | Text generation, models, embeddings, TTS, transcription |
| `venice-image.py` | Image generation (Flux, etc.) |
| `venice-video.py` | Video generation (Sora, WAN, Runway) |
| `venice-upscale.py` | Image upscaling |
| `venice-edit.py` | AI image editing |

---

# Part 1: Text & Audio

## Model Discovery & Selection

Venice has a huge model catalog spanning text, image, video, audio, and embeddings.

### Browse Models
```bash
# List all text models
python3 {baseDir}/scripts/venice.py models --type text

# List image models
python3 {baseDir}/scripts/venice.py models --type image

# List all model types
python3 {baseDir}/scripts/venice.py models --type text,image,video,audio,embedding

# Get details on a specific model
python3 {baseDir}/scripts/venice.py models --filter llama
```

### Model Selection Guide

| Need | Recommended Model | Why |
|------|------------------|-----|
| **Cheapest text** | `qwen3-4b` ($0.05/M in) | Tiny, fast, efficient |
| **Best uncensored** | `venice-uncensored` ($0.20/M in) | Venice's own uncensored model |
| **Best private + smart** | `deepseek-v3.2` ($0.40/M in) | Great reasoning, efficient |
| **Vision/multimodal** | `qwen3-vl-235b-a22b` ($0.25/M in) | Sees images |
| **Best coding** | `qwen3-coder-480b-a35b-instruct` ($0.75/M in) | Massive coder model |
| **Frontier (budget)** | `grok-41-fast` ($0.50/M in) | Fast, 262K context |
| **Frontier (max quality)** | `claude-opus-4-6` ($6/M in) | Best overall quality |
| **Reasoning** | `kimi-k2-5` ($0.75/M in) | Strong chain-of-thought |
| **Web search** | Any model + `enable_web_search` | Built-in web search |

---

## Text Generation (Chat Completions)

### Basic Generation
```bash
# Simple prompt
python3 {baseDir}/scripts/venice.py chat "What is the meaning of life?"

# Choose a model
python3 {baseDir}/scripts/venice.py chat "Explain quantum computing" --model deepseek-v3.2

# System prompt
python3 {baseDir}/scripts/venice.py chat "Review this code" --system "You are a senior engineer."

# Read from stdin
echo "Summarize this" | python3 {baseDir}/scripts/venice.py chat --model qwen3-4b

# Stream output
python3 {baseDir}/scripts/venice.py chat "Write a story" --stream
```

### Web Search Integration
```bash
# Auto web search (model decides when to search)
python3 {baseDir}/scripts/venice.py chat "What happened in tech news today?" --web-search auto

# Force web search with citations
python3 {baseDir}/scripts/venice.py chat "Current Bitcoin price" --web-search on --web-citations

# Web scraping (extracts content from URLs in prompt)
python3 {baseDir}/scripts/venice.py chat "Summarize: https://example.com/article" --web-scrape
```

### Uncensored Mode
```bash
# Use Venice's own uncensored model
python3 {baseDir}/scripts/venice.py chat "Your question" --model venice-uncensored

# Disable Venice system prompts for raw model output
python3 {baseDir}/scripts/venice.py chat "Your prompt" --no-venice-system-prompt
```

### Reasoning Models
```bash
# Use a reasoning model with effort control
python3 {baseDir}/scripts/venice.py chat "Solve this math problem..." --model kimi-k2-5 --reasoning-effort high

# Strip thinking from output
python3 {baseDir}/scripts/venice.py chat "Debug this code" --model qwen3-4b --strip-thinking
```

### Advanced Options
```bash
# Temperature and token control
python3 {baseDir}/scripts/venice.py chat "Be creative" --temperature 1.2 --max-tokens 4000

# JSON output mode
python3 {baseDir}/scripts/venice.py chat "List 5 colors as JSON" --json

# Prompt caching (for repeated context)
python3 {baseDir}/scripts/venice.py chat "Question" --cache-key my-session-123

# Show usage stats
python3 {baseDir}/scripts/venice.py chat "Hello" --show-usage
```

---

## Embeddings

Generate vector embeddings for semantic search, RAG, and recommendations:

```bash
# Single text
python3 {baseDir}/scripts/venice.py embed "Venice is a private AI platform"

# Multiple texts (batch)
python3 {baseDir}/scripts/venice.py embed "first text" "second text" "third text"

# From file (one text per line)
python3 {baseDir}/scripts/venice.py embed --file texts.txt

# Output as JSON
python3 {baseDir}/scripts/venice.py embed "some text" --output json
```

Model: `text-embedding-bge-m3` (private, $0.15/M tokens)

---

## Text-to-Speech (TTS)

Convert text to speech with 60+ multilingual voices:

```bash
# Default voice
python3 {baseDir}/scripts/venice.py tts "Hello, welcome to Venice AI"

# Choose a voice
python3 {baseDir}/scripts/venice.py tts "Exciting news!" --voice af_nova

# List available voices
python3 {baseDir}/scripts/venice.py tts --list-voices

# Custom output path
python3 {baseDir}/scripts/venice.py tts "Some text" --output /tmp/speech.mp3

# Adjust speed
python3 {baseDir}/scripts/venice.py tts "Speaking slowly" --speed 0.8
```

**Popular voices:** `af_sky`, `af_nova`, `am_liam`, `bf_emma`, `zf_xiaobei` (Chinese), `jm_kumo` (Japanese)

Model: `tts-kokoro` (private, $3.50/M characters)

---

## Speech-to-Text (Transcription)

Transcribe audio files to text:

```bash
# Transcribe a file
python3 {baseDir}/scripts/venice.py transcribe audio.wav

# With timestamps
python3 {baseDir}/scripts/venice.py transcribe recording.mp3 --timestamps

# From URL
python3 {baseDir}/scripts/venice.py transcribe --url https://example.com/audio.wav
```

Supported formats: WAV, FLAC, MP3, M4A, AAC, MP4

Model: `nvidia/parakeet-tdt-0.6b-v3` (private, $0.0001/audio second)

---

## Check Balance

```bash
python3 {baseDir}/scripts/venice.py balance
```

---

# Part 2: Images & Video

## Pricing Overview

| Feature | Cost |
|---------|------|
| Image generation | ~$0.01-0.03 per image |
| Image upscale | ~$0.02-0.04 |
| Image edit | $0.04 |
| Video (WAN) | ~$0.10-0.50 |
| Video (Sora) | ~$0.50-2.00 |
| Video (Runway) | ~$0.20-1.00 |

Use `--quote` with video commands to check pricing before generation.

---

## Image Generation

```bash
# Basic generation
python3 {baseDir}/scripts/venice-image.py --prompt "a serene canal in Venice at sunset"

# Multiple images
python3 {baseDir}/scripts/venice-image.py --prompt "cyberpunk city" --count 4

# Custom dimensions
python3 {baseDir}/scripts/venice-image.py --prompt "portrait" --width 768 --height 1024

# List available models and styles
python3 {baseDir}/scripts/venice-image.py --list-models
python3 {baseDir}/scripts/venice-image.py --list-styles

# Use specific model and style
python3 {baseDir}/scripts/venice-image.py --prompt "fantasy" --model flux-2-pro --style-preset "Cinematic"

# Reproducible results with seed
python3 {baseDir}/scripts/venice-image.py --prompt "abstract" --seed 12345
```

**Key flags:** `--prompt`, `--model` (default: flux-2-max), `--count`, `--width`, `--height`, `--format` (webp/png/jpeg), `--resolution` (1K/2K/4K), `--aspect-ratio`, `--negative-prompt`, `--style-preset`, `--cfg-scale` (0-20), `--seed`, `--safe-mode`, `--hide-watermark`, `--embed-exif`

---

## Image Upscale

```bash
# 2x upscale
python3 {baseDir}/scripts/venice-upscale.py photo.jpg --scale 2

# 4x with AI enhancement
python3 {baseDir}/scripts/venice-upscale.py photo.jpg --scale 4 --enhance

# Enhanced with custom prompt
python3 {baseDir}/scripts/venice-upscale.py photo.jpg --enhance --enhance-prompt "sharpen details"

# From URL
python3 {baseDir}/scripts/venice-upscale.py --url "https://example.com/image.jpg" --scale 2
```

**Key flags:** `--scale` (1-4, default: 2), `--enhance` (AI enhancement), `--enhance-prompt`, `--enhance-creativity` (0.0-1.0), `--url`, `--output`

---

## Image Edit

AI-powered image editing:

```bash
# Add elements
python3 {baseDir}/scripts/venice-edit.py photo.jpg --prompt "add sunglasses"

# Modify scene
python3 {baseDir}/scripts/venice-edit.py photo.jpg --prompt "change the sky to sunset"

# Remove objects
python3 {baseDir}/scripts/venice-edit.py photo.jpg --prompt "remove the person in background"

# From URL
python3 {baseDir}/scripts/venice-edit.py --url "https://example.com/image.jpg" --prompt "colorize"
```

**Note:** The edit endpoint uses Qwen-Image which has some content restrictions.

---

## Video Generation

```bash
# Get price quote first
python3 {baseDir}/scripts/venice-video.py --quote --model wan-2.6-image-to-video --duration 10s

# Image-to-video (WAN - default)
python3 {baseDir}/scripts/venice-video.py --image photo.jpg --prompt "camera pans slowly" --duration 10s

# Image-to-video (Sora)
python3 {baseDir}/scripts/venice-video.py --image photo.jpg --prompt "cinematic" \
  --model sora-2-image-to-video --duration 8s --aspect-ratio 16:9 --skip-audio-param

# Video-to-video (Runway Gen4)
python3 {baseDir}/scripts/venice-video.py --video input.mp4 --prompt "anime style" \
  --model runway-gen4-turbo-v2v

# List models with available durations
python3 {baseDir}/scripts/venice-video.py --list-models
```

**Key flags:** `--image` or `--video`, `--prompt`, `--model` (default: wan-2.6-image-to-video), `--duration`, `--resolution` (480p/720p/1080p), `--aspect-ratio`, `--audio`/`--no-audio`, `--quote`, `--timeout`

**Models:**
- **WAN** — Image-to-video, configurable audio, 5s-21s
- **Sora** — Requires `--aspect-ratio`, use `--skip-audio-param`
- **Runway** — Video-to-video transformation

---

# Tips & Ideas

### 🔍 Web Search + LLM = Research Assistant
Use `--web-search on --web-citations` to build a research workflow. Venice searches the web, synthesizes results, and cites sources — all in one API call.

### 🔓 Uncensored Creative Content
Venice's uncensored models work for both text AND images. No guardrails blocking legitimate creative use cases.

### 🎯 Prompt Caching for Agents
If you're running an agent loop that sends the same system prompt repeatedly, use `--cache-key` to get up to 90% cost savings.

### 🎤 Audio Pipeline
Combine TTS and transcription: generate spoken content with `tts`, process audio with `transcribe`. Both are private inference.

### 🎬 Video Workflow
1. Generate or find a base image
2. Use `--quote` to estimate video cost
3. Generate with appropriate duration/model
4. Videos take 1-5 minutes depending on settings

---

## Troubleshooting

| Problem | Solution |
|---------|----------|
| `VENICE_API_KEY not set` | Set env var or configure in `~/.clawdbot/clawdbot.json` |
| `Invalid API key` | Verify at [venice.ai/settings/api](https://venice.ai/settings/api) |
| `Model not found` | Run `--list-models` to see available; use `--no-validate` for new models |
| Rate limited | Check `--show-usage` output |
| Video stuck | Videos can take 1-5 min; use `--timeout 600` for long ones |

## Resources

- **API Docs**: [docs.venice.ai](https://docs.venice.ai)
- **Status**: [veniceai-status.com](https://veniceai-status.com)
- **Discord**: [discord.gg/askvenice](https://discord.gg/askvenice)

## [Additional Markdown]

### references/api.md

# Venice AI API Reference

**Base URL:** `https://api.venice.ai/api/v1`

**Authentication:** All requests require `Authorization: Bearer <VENICE_API_KEY>`

Venice implements the **OpenAI API specification** — any OpenAI-compatible client works by changing the base URL.

---

## Chat Completions

### Create Chat Completion
```
POST /chat/completions
```

**Request Body:**
```json
{
  "model": "deepseek-v3.2",
  "messages": [
    {"role": "system", "content": "You are a helpful assistant."},
    {"role": "user", "content": "Hello!"}
  ],
  "temperature": 0.7,
  "max_tokens": 4096,
  "stream": false,
  "response_format": {"type": "json_object"},
  "reasoning_effort": "medium",
  "prompt_cache_key": "session-123",
  "venice_parameters": {
    "enable_web_search": "auto",
    "enable_web_citations": true,
    "enable_web_scraping": false,
    "include_venice_system_prompt": true,
    "character_slug": "coder-dan",
    "strip_thinking_response": false,
    "disable_thinking": false,
    "include_search_results_in_stream": false,
    "return_search_results_as_documents": false
  }
}
```

**Venice Parameters (unique to Venice):**

| Parameter | Type | Default | Description |
|-----------|------|---------|-------------|
| `enable_web_search` | `"off"/"on"/"auto"` | `"off"` | LLM-integrated web search. "auto" lets the model decide. |
| `enable_web_citations` | bool | false | Request `[REF]0[/REF]` citation format in responses |
| `enable_web_scraping` | bool | false | Scrape URLs found in user messages to augment context |
| `include_venice_system_prompt` | bool | true | Include Venice's default uncensored system prompt |
| `character_slug` | string | — | Use a Venice public character persona |
| `strip_thinking_response` | bool | false | Strip `<think>` tags server-side |
| `disable_thinking` | bool | false | Disable reasoning entirely |
| `include_search_results_in_stream` | bool | false | Emit search results as first SSE chunk |
| `return_search_results_as_documents` | bool | false | Return search results as OpenAI-compatible tool call |

**Response:**
```json
{
  "id": "chatcmpl-...",
  "object": "chat.completion",
  "model": "deepseek-v3.2",
  "choices": [{
    "index": 0,
    "message": {
      "role": "assistant",
      "content": "Hello! How can I help?",
      "reasoning_content": "The user said hello..."
    },
    "finish_reason": "stop"
  }],
  "usage": {
    "prompt_tokens": 15,
    "completion_tokens": 8,
    "total_tokens": 23,
    "prompt_tokens_details": {
      "cached_tokens": 0,
      "cache_creation_input_tokens": 0
    }
  }
}
```

**Model Feature Suffixes:** Append parameters to model name: `qwen3-4b:strip_thinking_response=true:disable_thinking=true`

### Reasoning Models

Supported: `claude-opus-4-6`, `grok-41-fast`, `kimi-k2-5`, `gemini-3-pro-preview`, `qwen3-235b-a22b-thinking-2507`, `qwen3-4b`, `deepseek-ai-DeepSeek-R1`

Control via `reasoning_effort`: `low` | `medium` | `high`

### Prompt Caching

Automatic for most models (>1024 tokens). Use `prompt_cache_key` for routing affinity.
Claude requires explicit `cache_control: {"type": "ephemeral"}` markers.

| Model | Min Tokens | Cache Life | Read Discount |
|-------|-----------|------------|---------------|
| Claude Opus 4.6 | ~4,000 | 5 min | 90% |
| GPT-5.2 | 1,024 | 5-10 min | 90% |
| Gemini | ~1,024 | 1 hour | 75-90% |
| DeepSeek | ~1,024 | 5 min | 50% |

---

## Models

### List Models
```
GET /models?type={text|image|video|audio|embedding}
```

**Response:**
```json
{
  "data": [{
    "id": "deepseek-v3.2",
    "type": "text",
    "model_spec": {
      "description": "DeepSeek V3.2",
      "offline": false,
      "beta": false,
      "availableForPrivateInference": true,
      "deprecation": {"date": null},
      "constraints": {
        "max_context_length": 164000
      }
    }
  }]
}
```

---

## Embeddings

### Generate Embeddings
```
POST /embeddings
```

**Request:**
```json
{
  "model": "text-embedding-bge-m3",
  "input": "Your text here"
}
```

Or batch: `"input": ["text1", "text2", "text3"]`

**Response:**
```json
{
  "data": [{
    "index": 0,
    "embedding": [0.123, -0.456, ...],
    "object": "embedding"
  }],
  "usage": {"prompt_tokens": 5, "total_tokens": 5}
}
```

---

## Audio

### Text-to-Speech
```
POST /audio/speech
```

**Request:**
```json
{
  "model": "tts-kokoro",
  "input": "Hello world",
  "voice": "af_sky",
  "speed": 1.0
}
```

**Response:** Audio bytes (MP3). Content-Type: audio/mpeg

**Available voices (60+):**
- English US: `af_sky`, `af_nova`, `af_bella`, `am_adam`, `am_liam`
- English UK: `bf_emma`, `bf_isabella`, `bm_daniel`, `bm_george`
- Chinese: `zf_xiaobei`, `zf_xiaoni`, `zm_yunjian`
- Japanese: `jf_alpha`, `jm_kumo`
- And many more (French, Hindi, Italian, Portuguese, Spanish)

Prefix: a=American, b=British, z=Chinese, j=Japanese; f=female, m=male

### Speech-to-Text (Transcription)
```
POST /audio/transcriptions
```

**Request:** Multipart form data
- `file`: Audio file (WAV, FLAC, MP3, M4A, AAC, MP4)
- `model`: `nvidia/parakeet-tdt-0.6b-v3`
- `timestamps`: `true` (optional, word-level timing)

**Response:**
```json
{
  "text": "Transcribed text here..."
}
```

---

## Images

### Generate Image
```
POST /images/generations
```

### Edit Image
```
POST /images/edits
```

### Upscale Image
```
POST /images/upscale
```

> See `venice-image.py`, `venice-upscale.py`, and `venice-edit.py` in the scripts folder for CLI usage.

---

## Video

### Generate Video
```
POST /video/generate
```

### Get Video Quote
```
POST /video/generate/quote
```

> See `venice-video.py` in the scripts folder for CLI usage.

---

## Response Headers

All authenticated requests include useful headers:

| Header | Description |
|--------|-------------|
| `x-venice-balance-usd` | USD credit balance |
| `x-venice-balance-diem` | DIEM token balance |
| `x-venice-balance-vcu` | Venice Compute Units |
| `x-venice-model-id` | Model used for inference |
| `x-ratelimit-remaining-requests` | Remaining request quota |
| `x-ratelimit-remaining-tokens` | Remaining token quota |
| `CF-RAY` | Request ID (for support) |

---

## Pricing Quick Reference

### Text (per 1M tokens)

| Model | Input | Output | Privacy |
|-------|-------|--------|---------|
| qwen3-4b | $0.05 | $0.15 | Private |
| venice-uncensored | $0.20 | $0.90 | Private |
| deepseek-v3.2 | $0.40 | $1.00 | Private |
| mistral-31-24b | $0.50 | $2.00 | Private |
| llama-3.3-70b | $0.70 | $2.80 | Private |
| grok-41-fast | $0.50 | $1.25 | Anonymized |
| openai-gpt-52 | $2.19 | $17.50 | Anonymized |
| claude-opus-4-6 | $6.00 | $30.00 | Anonymized |

### Other

| Feature | Cost |
|---------|------|
| Embeddings (BGE-M3) | $0.15/M tokens input |
| TTS (Kokoro) | $3.50/M characters |
| Speech-to-Text (Parakeet) | $0.0001/audio second |
| Web Search | $10/1K calls |
| Web Scraping | $10/1K calls |
| Images | $0.01-$0.23/image |
| Video | Variable (use quote API) |

---

## Resources

- **Docs:** https://docs.venice.ai
- **Status:** https://veniceai-status.com
- **Discord:** https://discord.gg/askvenice
- **Twitter:** https://x.com/AskVenice


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "jonisjongithub",
  "slug": "venice-ai",
  "displayName": "Venice AI",
  "latest": {
    "version": "2.0.0",
    "publishedAt": 1770492339635,
    "commit": "https://github.com/openclaw/skills/commit/ee8f3c92b65aad42ed2e6f22a7f888b7fd24c547"
  },
  "history": [
    {
      "version": "1.0.1",
      "publishedAt": 1770445273865,
      "commit": "https://github.com/openclaw/skills/commit/1f0d6b5ed0401d377e8dfacfbf650a1b9adac86a"
    },
    {
      "version": "1.0.0",
      "publishedAt": 1770159052393,
      "commit": "https://github.com/clawdbot/skills/commit/4b3f5cedce292de1629ef03a4b177ec395969ea2"
    }
  ]
}
```

### scripts/venice-edit.py

```python
#!/usr/bin/env python3
"""Edit images via Venice AI Image Edit API."""

import argparse
import datetime as dt
import io
import json
import sys
import urllib.error
import urllib.request
from pathlib import Path

# Import shared utilities
sys.path.insert(0, str(Path(__file__).parent))
from venice_common import require_api_key, print_media_line, get_mime_type, USER_AGENT, API_BASE


def edit_image_from_file(
    api_key: str,
    image_path: Path,
    prompt: str,
) -> bytes:
    """
    Edit an image via Venice API using multipart file upload.
    Returns raw image bytes.
    """
    url = f"{API_BASE}/image/edit"
    
    # Build multipart form data
    boundary = "----VeniceEditBoundary"
    
    # Read image
    image_data = image_path.read_bytes()
    filename = image_path.name
    mime = get_mime_type(filename)
    
    body = io.BytesIO()
    
    # Add image file
    body.write(f'--{boundary}\r\n'.encode())
    body.write(f'Content-Disposition: form-data; name="image"; filename="{filename}"\r\n'.encode())
    body.write(f'Content-Type: {mime}\r\n\r\n'.encode())
    body.write(image_data)
    body.write(b'\r\n')
    
    # Add prompt
    body.write(f'--{boundary}\r\n'.encode())
    body.write(b'Content-Disposition: form-data; name="prompt"\r\n\r\n')
    body.write(prompt.encode())
    body.write(b'\r\n')
    
    # End boundary
    body.write(f'--{boundary}--\r\n'.encode())
    
    req = urllib.request.Request(
        url,
        method="POST",
        headers={
            "Authorization": f"Bearer {api_key}",
            "Content-Type": f"multipart/form-data; boundary={boundary}",
            "User-Agent": USER_AGENT,
        },
        data=body.getvalue(),
    )
    
    try:
        with urllib.request.urlopen(req, timeout=180) as resp:
            return resp.read()
    except urllib.error.HTTPError as e:
        error_body = e.read().decode("utf-8", errors="replace")
        raise RuntimeError(f"Venice API error ({e.code}): {error_body}") from e


def edit_image_from_url(
    api_key: str,
    image_url: str,
    prompt: str,
) -> bytes:
    """
    Edit an image via Venice API using a URL.
    Returns raw image bytes.
    """
    
    url = f"{API_BASE}/image/edit"
    
    payload = {
        "image": image_url,
        "prompt": prompt,
    }
    
    body = json.dumps(payload).encode("utf-8")
    
    req = urllib.request.Request(
        url,
        method="POST",
        headers={
            "Authorization": f"Bearer {api_key}",
            "Content-Type": "application/json",
            "User-Agent": USER_AGENT,
        },
        data=body,
    )
    
    try:
        with urllib.request.urlopen(req, timeout=180) as resp:
            return resp.read()
    except urllib.error.HTTPError as e:
        error_body = e.read().decode("utf-8", errors="replace")
        raise RuntimeError(f"Venice API error ({e.code}): {error_body}") from e


def main() -> int:
    ap = argparse.ArgumentParser(
        description="Edit images via Venice AI API. The AI interprets your prompt to determine what to modify."
    )
    ap.add_argument("image", nargs="?", help="Path to image file to edit (or use --url)")
    ap.add_argument("--url", help="URL of image to edit (http:// or https://)")
    ap.add_argument("--prompt", "-p", required=True, help="Edit instructions (e.g., 'add sunglasses', 'change sky to sunset')")
    ap.add_argument("--out-dir", help="Output directory (default: same as input or current dir for URLs)")
    ap.add_argument("--output", "-o", help="Output filename (default: auto-generated)")
    args = ap.parse_args()

    # Validate input
    if not args.image and not args.url:
        print("Error: Either image path or --url is required", file=sys.stderr)
        return 2
    if args.image and args.url:
        print("Error: Provide either image path or --url, not both", file=sys.stderr)
        return 2

    api_key = require_api_key()
    
    # Handle URL input
    if args.url:
        if not args.url.startswith(("http://", "https://")):
            print("Error: URL must start with http:// or https://", file=sys.stderr)
            return 2
        
        # Determine output path for URL input
        if args.output:
            out_path = Path(args.output).expanduser()
        else:
            out_dir = Path(args.out_dir).expanduser() if args.out_dir else Path.cwd()
            out_dir.mkdir(parents=True, exist_ok=True)
            timestamp = dt.datetime.now().strftime("%Y%m%d-%H%M%S")
            out_path = out_dir / f"edited-{timestamp}.png"
        
        out_path.parent.mkdir(parents=True, exist_ok=True)
        
        print(f"Editing: {args.url[:60]}{'...' if len(args.url) > 60 else ''}")
        print(f"  Prompt: {args.prompt[:80]}{'...' if len(args.prompt) > 80 else ''}")
        
        try:
            result = edit_image_from_url(
                api_key=api_key,
                image_url=args.url,
                prompt=args.prompt,
            )
        except RuntimeError as e:
            print(f"Error: {e}", file=sys.stderr)
            return 1
    else:
        # Handle file input
        image_path = Path(args.image).expanduser()
        if not image_path.exists():
            print(f"Error: Image not found: {image_path}", file=sys.stderr)
            return 2
        
        # Determine output path
        if args.output:
            out_path = Path(args.output).expanduser()
        else:
            out_dir = Path(args.out_dir).expanduser() if args.out_dir else image_path.parent
            out_dir.mkdir(parents=True, exist_ok=True)
            timestamp = dt.datetime.now().strftime("%Y%m%d-%H%M%S")
            suffix = image_path.suffix or ".png"
            out_path = out_dir / f"{image_path.stem}-edited-{timestamp}{suffix}"
        
        out_path.parent.mkdir(parents=True, exist_ok=True)
        
        print(f"Editing: {image_path.name}")
        print(f"  Prompt: {args.prompt[:80]}{'...' if len(args.prompt) > 80 else ''}")
        
        try:
            result = edit_image_from_file(
                api_key=api_key,
                image_path=image_path,
                prompt=args.prompt,
            )
        except RuntimeError as e:
            print(f"Error: {e}", file=sys.stderr)
            return 1
    
    out_path.write_bytes(result)
    print(f"\nSaved: {out_path.as_posix()}")
    print(f"Size: {len(result) / 1024:.1f}KB")
    
    print_media_line(out_path)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
```

### scripts/venice-image.py

```python
#!/usr/bin/env python3
"""Generate images via Venice AI Image API."""

import argparse
import base64
import json
import random
import re
import sys
import urllib.error
import urllib.request
from pathlib import Path

# Import shared utilities
sys.path.insert(0, str(Path(__file__).parent))
from venice_common import (
    require_api_key,
    list_models,
    print_models,
    validate_model,
    print_media_line,
    default_out_dir,
    USER_AGENT,
)

DEFAULT_MODEL = "flux-2-max"


def slugify(text: str, max_len: int = 40) -> str:
    """Convert text to URL-safe slug."""
    text = text.lower().strip()
    text = re.sub(r"[^a-z0-9]+", "-", text)
    text = re.sub(r"-{2,}", "-", text).strip("-")
    return (text or "image")[:max_len]


def pick_prompts(count: int) -> list[str]:
    """Generate random creative prompts."""
    subjects = [
        "a Venetian canal at golden hour",
        "a cyberpunk market street",
        "a minimalist sculpture",
        "an ancient library interior",
        "a bioluminescent forest",
        "a steampunk airship",
        "a serene Japanese garden",
    ]
    styles = [
        "cinematic photography",
        "oil painting style",
        "architectural visualization",
        "editorial photo",
        "concept art",
        "hyperrealistic render",
        "impressionist painting",
    ]
    moods = [
        "dramatic lighting",
        "soft morning light",
        "neon glow",
        "foggy atmosphere",
        "warm sunset tones",
        "cool blue hour",
    ]
    return [
        f"{random.choice(styles)} of {random.choice(subjects)}, {random.choice(moods)}"
        for _ in range(count)
    ]


def list_styles(api_key: str) -> list[str]:
    """Fetch available image styles from Venice API."""
    url = "https://api.venice.ai/api/v1/image/styles"
    req = urllib.request.Request(
        url,
        method="GET",
        headers={
            "Authorization": f"Bearer {api_key}",
            "User-Agent": USER_AGENT,
        },
    )
    try:
        with urllib.request.urlopen(req, timeout=30) as resp:
            data = json.loads(resp.read().decode("utf-8"))
            return data.get("data", [])
    except urllib.error.HTTPError as e:
        error_body = e.read().decode("utf-8", errors="replace")
        raise RuntimeError(f"Venice API error ({e.code}): {error_body}") from e


def generate_image(
    api_key: str,
    prompt: str,
    model: str,
    width: int,
    height: int,
    fmt: str,
    cfg_scale: float | None,
    seed: int | None,
    negative_prompt: str | None,
    style_preset: str | None,
    resolution: str | None,
    aspect_ratio: str | None,
    safe_mode: bool,
    hide_watermark: bool,
    variants: int = 1,
    embed_exif: bool = False,
    lora_strength: int | None = None,
    enable_web_search: bool = False,
    steps: int | None = None,
) -> dict:
    """Call Venice Image Generate API.
    
    Args:
        variants: Number of images to generate (1-4). More efficient than multiple calls.
        embed_exif: Embed prompt generation info in EXIF metadata.
        lora_strength: LoRA strength 0-100 for applicable models.
        enable_web_search: Enable web search for image generation.
        steps: Number of inference steps (model-dependent).
    """
    url = "https://api.venice.ai/api/v1/image/generate"

    payload: dict = {
        "model": model,
        "prompt": prompt,
        "width": width,
        "height": height,
        "format": fmt,
        "safe_mode": safe_mode,
        "hide_watermark": hide_watermark,
    }

    # Use variants for efficient batch generation (API supports 1-4)
    if variants > 1:
        payload["variants"] = min(variants, 4)

    if cfg_scale is not None:
        payload["cfg_scale"] = cfg_scale
    if seed is not None:
        payload["seed"] = seed
    if negative_prompt:
        payload["negative_prompt"] = negative_prompt
    if style_preset:
        payload["style_preset"] = style_preset
    if resolution:
        payload["resolution"] = resolution
    if aspect_ratio:
        payload["aspect_ratio"] = aspect_ratio
    if embed_exif:
        payload["embed_exif_metadata"] = True
    if lora_strength is not None:
        payload["lora_strength"] = lora_strength
    if enable_web_search:
        payload["enable_web_search"] = True
    if steps is not None:
        payload["steps"] = steps

    body = json.dumps(payload).encode("utf-8")
    req = urllib.request.Request(
        url,
        method="POST",
        headers={
            "Authorization": f"Bearer {api_key}",
            "Content-Type": "application/json",
            "User-Agent": USER_AGENT,
        },
        data=body,
    )

    try:
        with urllib.request.urlopen(req, timeout=120) as resp:
            return json.loads(resp.read().decode("utf-8"))
    except urllib.error.HTTPError as e:
        error_body = e.read().decode("utf-8", errors="replace")
        raise RuntimeError(f"Venice API error ({e.code}): {error_body}") from e


def write_gallery(out_dir: Path, items: list[dict]) -> None:
    """Generate HTML thumbnail gallery."""
    thumbs = "\n".join(
        f"""<figure>
  <a href="{it['file']}"><img src="{it['file']}" loading="lazy" /></a>
  <figcaption>{it['prompt'][:100]}{'...' if len(it['prompt']) > 100 else ''}</figcaption>
</figure>"""
        for it in items
    )

    html = f"""<!doctype html>
<meta charset="utf-8" />
<title>Venice Image Gallery</title>
<style>
  :root {{ color-scheme: dark; }}
  body {{ margin: 24px; font: 14px/1.4 ui-sans-serif, system-ui; background: #0b0f14; color: #e8edf2; }}
  h1 {{ font-size: 18px; margin: 0 0 16px; }}
  .grid {{ display: grid; grid-template-columns: repeat(auto-fill, minmax(280px, 1fr)); gap: 16px; }}
  figure {{ margin: 0; padding: 12px; border: 1px solid #1e2a36; border-radius: 14px; background: #0f1620; }}
  img {{ width: 100%; height: auto; border-radius: 10px; display: block; }}
  figcaption {{ margin-top: 10px; color: #b7c2cc; font-size: 13px; }}
  code {{ color: #9cd1ff; }}
</style>
<h1>Venice Image Gallery</h1>
<p>Output: <code>{out_dir.as_posix()}</code></p>
<div class="grid">
{thumbs}
</div>
"""
    (out_dir / "index.html").write_text(html, encoding="utf-8")


def main() -> int:
    ap = argparse.ArgumentParser(description="Generate images via Venice AI API.")
    ap.add_argument("--prompt", help="Image description. If omitted, generates random prompts.")
    ap.add_argument("--model", default=DEFAULT_MODEL, help=f"Model ID (default: {DEFAULT_MODEL})")
    ap.add_argument("--count", type=int, default=1, help="Number of images to generate (default: 1)")
    ap.add_argument("--width", type=int, default=1024, help="Image width 1-1280 (default: 1024)")
    ap.add_argument("--height", type=int, default=1024, help="Image height 1-1280 (default: 1024)")
    ap.add_argument("--format", dest="fmt", default="webp", choices=["jpeg", "png", "webp"], help="Output format (default: webp)")
    ap.add_argument("--cfg-scale", type=float, help="Prompt adherence 0-20 (default: 7.5)")
    ap.add_argument("--seed", type=int, help="Random seed for reproducibility")
    ap.add_argument("--negative-prompt", help="What to exclude from the image")
    ap.add_argument("--style-preset", help="Visual style preset")
    ap.add_argument("--resolution", help="Resolution preset (1K, 2K, 4K)")
    ap.add_argument("--aspect-ratio", help="Aspect ratio (1:1, 16:9, etc.)")
    ap.add_argument("--safe-mode", action="store_true", default=False, help="Blur adult content (default: false)")
    ap.add_argument("--no-safe-mode", action="store_false", dest="safe_mode", help="Disable safe mode")
    ap.add_argument("--hide-watermark", action="store_true", help="Remove Venice watermark")
    ap.add_argument("--embed-exif", action="store_true", help="Embed prompt info in image EXIF metadata")
    ap.add_argument("--lora-strength", type=int, help="LoRA strength 0-100 for applicable models")
    ap.add_argument("--enable-web-search", action="store_true", help="Enable web search for image generation")
    ap.add_argument("--steps", type=int, help="Inference steps (model-dependent)")
    ap.add_argument("--out-dir", help="Output directory (default: auto-generated)")
    ap.add_argument("--list-models", action="store_true", help="List available image models and exit")
    ap.add_argument("--list-styles", action="store_true", help="List available style presets and exit")
    ap.add_argument("--no-validate", action="store_true", help="Skip model validation")
    args = ap.parse_args()

    api_key = require_api_key()

    # Handle --list-models
    if args.list_models:
        try:
            models = list_models(api_key, "image")
            print_models(models)
            return 0
        except RuntimeError as e:
            print(f"Error: {e}", file=sys.stderr)
            return 1

    # Handle --list-styles
    if args.list_styles:
        try:
            styles = list_styles(api_key)
            print("\nAvailable Image Styles:")
            print("-" * 40)
            for style in styles:
                print(f"  {style}")
            print(f"\nTotal: {len(styles)} styles")
            print("\nUsage: --style-preset \"Style Name\"")
            return 0
        except RuntimeError as e:
            print(f"Error: {e}", file=sys.stderr)
            return 1

    # Validate model if not skipped
    if not args.no_validate:
        exists, available = validate_model(api_key, args.model, "image")
        if not exists and available:
            print(f"Error: Model '{args.model}' not found or unavailable.", file=sys.stderr)
            print(f"Available image models: {', '.join(available)}", file=sys.stderr)
            return 2

    out_dir = Path(args.out_dir).expanduser() if args.out_dir else default_out_dir("venice-image")
    out_dir.mkdir(parents=True, exist_ok=True)

    items: list[dict] = []
    image_counter = 0
    
    # If using same prompt for multiple images, use variants for efficiency (up to 4 per request)
    if args.prompt:
        remaining = args.count
        batch_num = 0
        
        while remaining > 0:
            batch_num += 1
            variants = min(remaining, 4)  # API max is 4 variants per request
            
            print(f"[Batch {batch_num}] Generating {variants} image(s): {args.prompt[:60]}{'...' if len(args.prompt) > 60 else ''}")
            
            try:
                res = generate_image(
                    api_key=api_key,
                    prompt=args.prompt,
                    model=args.model,
                    width=args.width,
                    height=args.height,
                    fmt=args.fmt,
                    cfg_scale=args.cfg_scale,
                    seed=args.seed,
                    negative_prompt=args.negative_prompt,
                    style_preset=args.style_preset,
                    resolution=args.resolution,
                    aspect_ratio=args.aspect_ratio,
                    safe_mode=args.safe_mode,
                    hide_watermark=args.hide_watermark,
                    variants=variants,
                    embed_exif=args.embed_exif,
                    lora_strength=args.lora_strength,
                    enable_web_search=args.enable_web_search,
                    steps=args.steps,
                )
            except RuntimeError as e:
                print(f"  Error: {e}", file=sys.stderr)
                remaining -= variants
                continue

            images = res.get("images", [])
            if not images:
                print(f"  Warning: No images returned", file=sys.stderr)
                remaining -= variants
                continue

            for img_idx, image_b64 in enumerate(images):
                image_counter += 1
                filename = f"{image_counter:03d}-{slugify(args.prompt)}.{args.fmt}"
                filepath = out_dir / filename

                try:
                    filepath.write_bytes(base64.b64decode(image_b64))
                    print(f"  Saved: {filename}")
                    items.append({"prompt": args.prompt, "file": filename})
                except Exception as e:
                    print(f"  Error saving image: {e}", file=sys.stderr)
            
            remaining -= variants
    else:
        # Different prompts for each image - can't use variants
        prompts = pick_prompts(args.count)
        
        for idx, prompt in enumerate(prompts, start=1):
            print(f"[{idx}/{len(prompts)}] {prompt[:80]}{'...' if len(prompt) > 80 else ''}")

            try:
                res = generate_image(
                    api_key=api_key,
                    prompt=prompt,
                    model=args.model,
                    width=args.width,
                    height=args.height,
                    fmt=args.fmt,
                    cfg_scale=args.cfg_scale,
                    seed=args.seed,
                    negative_prompt=args.negative_prompt,
                    style_preset=args.style_preset,
                    resolution=args.resolution,
                    aspect_ratio=args.aspect_ratio,
                    safe_mode=args.safe_mode,
                    hide_watermark=args.hide_watermark,
                    embed_exif=args.embed_exif,
                    lora_strength=args.lora_strength,
                    enable_web_search=args.enable_web_search,
                    steps=args.steps,
                )
            except RuntimeError as e:
                print(f"  Error: {e}", file=sys.stderr)
                continue

            images = res.get("images", [])
            if not images:
                print(f"  Warning: No images returned", file=sys.stderr)
                continue

            for img_idx, image_b64 in enumerate(images):
                image_counter += 1
                suffix = f"-{img_idx + 1}" if len(images) > 1 else ""
                filename = f"{image_counter:03d}{suffix}-{slugify(prompt)}.{args.fmt}"
                filepath = out_dir / filename

                try:
                    filepath.write_bytes(base64.b64decode(image_b64))
                    print(f"  Saved: {filename}")
                    items.append({"prompt": prompt, "file": filename})
                except Exception as e:
                    print(f"  Error saving image: {e}", file=sys.stderr)

    if items:
        (out_dir / "prompts.json").write_text(
            json.dumps(items, indent=2), encoding="utf-8"
        )
        write_gallery(out_dir, items)
        print(f"\nGallery: {(out_dir / 'index.html').as_posix()}")
        
        # Print MEDIA: line for Clawdbot auto-attach (first image)
        first_file = out_dir / items[0]["file"]
        print_media_line(first_file)

    return 0 if items else 1


if __name__ == "__main__":
    raise SystemExit(main())
```

### scripts/venice-upscale.py

```python
#!/usr/bin/env python3
"""Upscale images via Venice AI Image Upscale API."""

import argparse
import base64
import datetime as dt
import io
import json
import sys
import urllib.error
import urllib.request
from pathlib import Path

# Import shared utilities
sys.path.insert(0, str(Path(__file__).parent))
from venice_common import require_api_key, print_media_line, get_mime_type, USER_AGENT, API_BASE


def upscale_image_from_file(
    api_key: str,
    image_path: Path,
    scale: int = 2,
    enhance: bool = False,
    enhance_prompt: str | None = None,
    enhance_creativity: float | None = None,
    replication: float | None = None,
) -> bytes:
    """
    Upscale an image via Venice API using multipart file upload.
    Returns raw image bytes.
    """
    url = f"{API_BASE}/image/upscale"
    
    # Build multipart form data
    boundary = "----VeniceUpscaleBoundary"
    
    parts = []
    
    # Add image file
    image_data = image_path.read_bytes()
    filename = image_path.name
    mime = get_mime_type(filename)
    
    parts.append(
        f'--{boundary}\r\n'
        f'Content-Disposition: form-data; name="image"; filename="{filename}"\r\n'
        f'Content-Type: {mime}\r\n\r\n'
    )
    
    # Add scale parameter
    parts.append(
        f'--{boundary}\r\n'
        f'Content-Disposition: form-data; name="scale"\r\n\r\n'
        f'{scale}\r\n'
    )
    
    # Add enhance parameter
    parts.append(
        f'--{boundary}\r\n'
        f'Content-Disposition: form-data; name="enhance"\r\n\r\n'
        f'{"true" if enhance else "false"}\r\n'
    )
    
    # Optional parameters
    if enhance_prompt:
        parts.append(
            f'--{boundary}\r\n'
            f'Content-Disposition: form-data; name="enhancePrompt"\r\n\r\n'
            f'{enhance_prompt}\r\n'
        )
    
    if enhance_creativity is not None:
        parts.append(
            f'--{boundary}\r\n'
            f'Content-Disposition: form-data; name="enhanceCreativity"\r\n\r\n'
            f'{enhance_creativity}\r\n'
        )
    
    if replication is not None:
        parts.append(
            f'--{boundary}\r\n'
            f'Content-Disposition: form-data; name="replication"\r\n\r\n'
            f'{replication}\r\n'
        )
    
    # Build body
    body = io.BytesIO()
    body.write(parts[0].encode())
    body.write(image_data)
    body.write(b'\r\n')
    for part in parts[1:]:
        body.write(part.encode())
    body.write(f'--{boundary}--\r\n'.encode())
    
    req = urllib.request.Request(
        url,
        method="POST",
        headers={
            "Authorization": f"Bearer {api_key}",
            "Content-Type": f"multipart/form-data; boundary={boundary}",
            "User-Agent": USER_AGENT,
        },
        data=body.getvalue(),
    )
    
    try:
        with urllib.request.urlopen(req, timeout=180) as resp:
            return resp.read()
    except urllib.error.HTTPError as e:
        error_body = e.read().decode("utf-8", errors="replace")
        raise RuntimeError(f"Venice API error ({e.code}): {error_body}") from e


def _fetch_url_as_base64(url: str) -> str:
    """Download an HTTP(S) URL and return as raw base64 string."""
    req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
    with urllib.request.urlopen(req, timeout=60) as resp:
        data = resp.read()
        return base64.b64encode(data).decode("ascii")


def upscale_image_from_url(
    api_key: str,
    image_url: str,
    scale: int = 2,
    enhance: bool = False,
    enhance_prompt: str | None = None,
    enhance_creativity: float | None = None,
    replication: float | None = None,
) -> bytes:
    """
    Upscale an image via Venice API using a URL or base64 data URL.
    HTTP(S) URLs are downloaded and converted to base64 first.
    Returns raw image bytes.
    """
    
    # API requires base64, not HTTP URLs
    if image_url.startswith(("http://", "https://")):
        image_url = _fetch_url_as_base64(image_url)
    elif image_url.startswith("data:"):
        # Extract base64 from data URL
        if ";base64," in image_url:
            image_url = image_url.split(";base64,", 1)[1]
    
    url = f"{API_BASE}/image/upscale"
    
    payload: dict = {
        "image": image_url,
        "scale": scale,
        "enhance": enhance,
    }
    
    if enhance_prompt:
        payload["enhancePrompt"] = enhance_prompt
    if enhance_creativity is not None:
        payload["enhanceCreativity"] = enhance_creativity
    if replication is not None:
        payload["replication"] = replication
    
    body = json.dumps(payload).encode("utf-8")
    
    req = urllib.request.Request(
        url,
        method="POST",
        headers={
            "Authorization": f"Bearer {api_key}",
            "Content-Type": "application/json",
            "User-Agent": USER_AGENT,
        },
        data=body,
    )
    
    try:
        with urllib.request.urlopen(req, timeout=180) as resp:
            return resp.read()
    except urllib.error.HTTPError as e:
        error_body = e.read().decode("utf-8", errors="replace")
        raise RuntimeError(f"Venice API error ({e.code}): {error_body}") from e


def main() -> int:
    ap = argparse.ArgumentParser(description="Upscale images via Venice AI API.")
    ap.add_argument("image", nargs="?", help="Path to image file to upscale (or use --url)")
    ap.add_argument("--url", help="URL of image to upscale (http:// or https://)")
    ap.add_argument("--scale", type=int, default=2, choices=[1, 2, 3, 4],
                    help="Upscale factor 1-4 (default: 2)")
    ap.add_argument("--enhance", action="store_true",
                    help="Apply AI enhancement during upscale")
    ap.add_argument("--enhance-prompt", help="Description for enhancement (requires --enhance)")
    ap.add_argument("--enhance-creativity", type=float,
                    help="Creativity level 0.0-1.0 (requires --enhance)")
    ap.add_argument("--replication", type=float,
                    help="Replication factor 0.0-1.0 (preserves lines/noise, API default: 0.35)")
    ap.add_argument("--out-dir", help="Output directory (default: same as input or current dir for URLs)")
    ap.add_argument("--output", "-o", help="Output filename (default: auto-generated)")
    args = ap.parse_args()

    # Validate input
    if not args.image and not args.url:
        print("Error: Either image path or --url is required", file=sys.stderr)
        return 2
    if args.image and args.url:
        print("Error: Provide either image path or --url, not both", file=sys.stderr)
        return 2

    api_key = require_api_key()
    
    # Handle URL input
    if args.url:
        if not args.url.startswith(("http://", "https://")):
            print("Error: URL must start with http:// or https://", file=sys.stderr)
            return 2
        
        # Determine output path for URL input
        if args.output:
            out_path = Path(args.output).expanduser()
        else:
            out_dir = Path(args.out_dir).expanduser() if args.out_dir else Path.cwd()
            out_dir.mkdir(parents=True, exist_ok=True)
            timestamp = dt.datetime.now().strftime("%Y%m%d-%H%M%S")
            out_path = out_dir / f"upscaled-{args.scale}x-{timestamp}.png"
        
        out_path.parent.mkdir(parents=True, exist_ok=True)
        
        print(f"Upscaling: {args.url[:60]}{'...' if len(args.url) > 60 else ''}")
        print(f"  Scale: {args.scale}x")
        print(f"  Enhance: {args.enhance}")
        
        try:
            result = upscale_image_from_url(
                api_key=api_key,
                image_url=args.url,
                scale=args.scale,
                enhance=args.enhance,
                enhance_prompt=args.enhance_prompt,
                enhance_creativity=args.enhance_creativity,
                replication=args.replication,
            )
        except RuntimeError as e:
            print(f"Error: {e}", file=sys.stderr)
            return 1
    else:
        # Handle file input
        image_path = Path(args.image).expanduser()
        if not image_path.exists():
            print(f"Error: Image not found: {image_path}", file=sys.stderr)
            return 2
        
        # Determine output path
        if args.output:
            out_path = Path(args.output).expanduser()
        else:
            out_dir = Path(args.out_dir).expanduser() if args.out_dir else image_path.parent
            out_dir.mkdir(parents=True, exist_ok=True)
            timestamp = dt.datetime.now().strftime("%Y%m%d-%H%M%S")
            suffix = image_path.suffix or ".png"
            out_path = out_dir / f"{image_path.stem}-upscaled-{args.scale}x-{timestamp}{suffix}"
        
        out_path.parent.mkdir(parents=True, exist_ok=True)
        
        print(f"Upscaling: {image_path.name}")
        print(f"  Scale: {args.scale}x")
        print(f"  Enhance: {args.enhance}")
        
        try:
            result = upscale_image_from_file(
                api_key=api_key,
                image_path=image_path,
                scale=args.scale,
                enhance=args.enhance,
                enhance_prompt=args.enhance_prompt,
                enhance_creativity=args.enhance_creativity,
                replication=args.replication,
            )
        except RuntimeError as e:
            print(f"Error: {e}", file=sys.stderr)
            return 1
    
    out_path.write_bytes(result)
    print(f"\nSaved: {out_path.as_posix()}")
    print(f"Size: {len(result) / 1024:.1f}KB")
    
    print_media_line(out_path)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
```

### scripts/venice-video.py

```python
#!/usr/bin/env python3
"""Generate videos via Venice AI Video API (queue + retrieve)."""

import argparse
import datetime as dt
import json
import sys
import time
import urllib.error
import urllib.request
from pathlib import Path

# Import shared utilities
sys.path.insert(0, str(Path(__file__).parent))
from venice_common import (
    require_api_key,
    list_models,
    print_models,
    validate_model,
    print_media_line,
    default_out_dir,
    file_to_data_url,
    USER_AGENT,
)

DEFAULT_MODEL = "wan-2.6-image-to-video"


def resolve_media_url(path_or_url: str) -> str:
    """Convert local path to data URL or return URL as-is."""
    if path_or_url.startswith(("http://", "https://", "data:")):
        return path_or_url

    filepath = Path(path_or_url).expanduser()
    if not filepath.exists():
        raise FileNotFoundError(f"File not found: {filepath}")

    return file_to_data_url(filepath)


def get_video_quote(
    api_key: str,
    model: str,
    duration: str,
    resolution: str,
    aspect_ratio: str | None,
    audio: bool | None,
) -> dict:
    """Get a price quote for video generation."""
    url = "https://api.venice.ai/api/v1/video/quote"

    payload: dict = {
        "model": model,
        "duration": duration,
        "resolution": resolution,
    }
    
    if aspect_ratio:
        payload["aspect_ratio"] = aspect_ratio
    if audio is not None:
        payload["audio"] = audio

    body = json.dumps(payload).encode("utf-8")
    req = urllib.request.Request(
        url,
        method="POST",
        headers={
            "Authorization": f"Bearer {api_key}",
            "Content-Type": "application/json",
            "User-Agent": USER_AGENT,
        },
        data=body,
    )

    try:
        with urllib.request.urlopen(req, timeout=30) as resp:
            return json.loads(resp.read().decode("utf-8"))
    except urllib.error.HTTPError as e:
        error_body = e.read().decode("utf-8", errors="replace")
        raise RuntimeError(f"Venice API error ({e.code}): {error_body}") from e


def queue_video(
    api_key: str,
    model: str,
    prompt: str,
    duration: str,
    image_url: str | None,
    video_url: str | None,
    negative_prompt: str | None,
    aspect_ratio: str | None,
    resolution: str,
    audio: bool | None,
    audio_url: str | None,
) -> dict:
    """Queue a video generation request."""
    url = "https://api.venice.ai/api/v1/video/queue"

    payload: dict = {
        "model": model,
        "prompt": prompt,
        "duration": duration,
        "resolution": resolution,
    }
    
    # Only include audio param if explicitly set (some models don't support it)
    if audio is not None:
        payload["audio"] = audio

    if image_url:
        payload["image_url"] = image_url
    if video_url:
        payload["video_url"] = video_url
    if negative_prompt:
        payload["negative_prompt"] = negative_prompt
    if aspect_ratio:
        payload["aspect_ratio"] = aspect_ratio
    if audio_url:
        payload["audio_url"] = audio_url

    body = json.dumps(payload).encode("utf-8")
    req = urllib.request.Request(
        url,
        method="POST",
        headers={
            "Authorization": f"Bearer {api_key}",
            "Content-Type": "application/json",
            "User-Agent": USER_AGENT,
        },
        data=body,
    )

    try:
        with urllib.request.urlopen(req, timeout=60) as resp:
            return json.loads(resp.read().decode("utf-8"))
    except urllib.error.HTTPError as e:
        error_body = e.read().decode("utf-8", errors="replace")
        raise RuntimeError(f"Venice API error ({e.code}): {error_body}") from e


def retrieve_video(
    api_key: str,
    model: str,
    queue_id: str,
    delete_on_completion: bool = True,
) -> tuple[str, bytes | None, dict]:
    """
    Check video status and retrieve if complete.
    Returns (status, video_bytes or None, timing_info).
    timing_info contains average_execution_time and execution_duration when available.
    """
    url = "https://api.venice.ai/api/v1/video/retrieve"

    payload = {
        "model": model,
        "queue_id": queue_id,
        "delete_media_on_completion": delete_on_completion,
    }

    body = json.dumps(payload).encode("utf-8")
    req = urllib.request.Request(
        url,
        method="POST",
        headers={
            "Authorization": f"Bearer {api_key}",
            "Content-Type": "application/json",
            "User-Agent": USER_AGENT,
        },
        data=body,
    )

    try:
        with urllib.request.urlopen(req, timeout=60) as resp:
            content_type = resp.headers.get("Content-Type", "")

            if "video/" in content_type:
                # Video is ready
                return "COMPLETED", resp.read(), {}

            # Still processing - JSON response
            data = json.loads(resp.read().decode("utf-8"))
            status = data.get("status", "UNKNOWN")
            timing_info = {
                "average_execution_time": data.get("average_execution_time"),
                "execution_duration": data.get("execution_duration"),
            }
            return status, None, timing_info

    except urllib.error.HTTPError as e:
        if e.code == 404:
            return "NOT_FOUND", None, {}
        error_body = e.read().decode("utf-8", errors="replace")
        raise RuntimeError(f"Venice API error ({e.code}): {error_body}") from e


def complete_video(api_key: str, model: str, queue_id: str) -> bool:
    """
    Mark a video as completed and delete from server storage.
    Use this to clean up videos downloaded with --no-delete.
    Returns True on success.
    """
    url = "https://api.venice.ai/api/v1/video/complete"

    payload = {
        "model": model,
        "queue_id": queue_id,
    }

    body = json.dumps(payload).encode("utf-8")
    req = urllib.request.Request(
        url,
        method="POST",
        headers={
            "Authorization": f"Bearer {api_key}",
            "Content-Type": "application/json",
            "User-Agent": USER_AGENT,
        },
        data=body,
    )

    try:
        with urllib.request.urlopen(req, timeout=30) as resp:
            data = json.loads(resp.read().decode("utf-8"))
            return data.get("success", False)
    except urllib.error.HTTPError as e:
        error_body = e.read().decode("utf-8", errors="replace")
        raise RuntimeError(f"Venice API error ({e.code}): {error_body}") from e


def main() -> int:
    ap = argparse.ArgumentParser(description="Generate videos via Venice AI API.")
    ap.add_argument("--image", help="Source image (local path or URL)")
    ap.add_argument("--video", help="Source video for video-to-video (local path or URL)")
    ap.add_argument("--prompt", help="Video description (1-2500 chars)")
    ap.add_argument("--model", default=DEFAULT_MODEL, help=f"Model ID (default: {DEFAULT_MODEL})")
    ap.add_argument("--duration", default="5s", help="Video duration (model-dependent, use --list-models to see options per model)")
    ap.add_argument("--resolution", default="720p", choices=["480p", "720p", "1080p"], help="Output resolution (default: 720p)")
    ap.add_argument("--aspect-ratio", help="Video aspect ratio (e.g., 16:9)")
    ap.add_argument("--audio", action="store_true", default=None, help="Generate audio track")
    ap.add_argument("--no-audio", action="store_false", dest="audio", help="Disable audio generation")
    ap.add_argument("--skip-audio-param", action="store_true", help="Don't send audio param (for models that don't support it)")
    ap.add_argument("--audio-url", help="Background music file (WAV/MP3, max 30s, 15MB)")
    ap.add_argument("--negative-prompt", help="What to avoid in the video")
    ap.add_argument("--out-dir", help="Output directory (default: auto-generated)")
    ap.add_argument("--poll-interval", type=int, default=10, help="Status check interval in seconds (default: 10)")
    ap.add_argument("--timeout", type=int, default=600, help="Max wait time in seconds (default: 600)")
    ap.add_argument("--no-delete", action="store_true", help="Don't delete server media after download")
    ap.add_argument("--complete", metavar="QUEUE_ID", help="Clean up a previously downloaded video (use with --model)")
    ap.add_argument("--list-models", action="store_true", help="List available video models and exit")
    ap.add_argument("--quote", action="store_true", help="Show price estimate and exit (no generation)")
    ap.add_argument("--no-validate", action="store_true", help="Skip model validation")
    args = ap.parse_args()

    api_key = require_api_key()

    # Handle --complete (cleanup)
    if args.complete:
        try:
            success = complete_video(api_key, args.model, args.complete)
            if success:
                print(f"Video {args.complete} cleaned up successfully")
                return 0
            else:
                print(f"Failed to clean up video {args.complete}", file=sys.stderr)
                return 1
        except RuntimeError as e:
            print(f"Error: {e}", file=sys.stderr)
            return 1

    # Handle --list-models
    if args.list_models:
        try:
            models = list_models(api_key, "video")
            print_models(models)
            return 0
        except RuntimeError as e:
            print(f"Error: {e}", file=sys.stderr)
            return 1

    # Handle --quote (price estimate)
    if args.quote:
        # Determine audio setting for quote
        audio_param = None if args.skip_audio_param else (args.audio if args.audio is not None else True)
        
        try:
            quote = get_video_quote(
                api_key=api_key,
                model=args.model,
                duration=args.duration,
                resolution=args.resolution,
                aspect_ratio=args.aspect_ratio,
                audio=audio_param,
            )
            price = quote.get("quote", 0)
            print(f"\nVideo Generation Price Quote")
            print(f"  Model: {args.model}")
            print(f"  Duration: {args.duration}")
            print(f"  Resolution: {args.resolution}")
            if args.aspect_ratio:
                print(f"  Aspect ratio: {args.aspect_ratio}")
            print(f"  Audio: {audio_param if audio_param is not None else '(default)'}")
            print(f"\n  Estimated cost: ${price:.4f} USD")
            return 0
        except RuntimeError as e:
            print(f"Error getting quote: {e}", file=sys.stderr)
            return 1

    # Validate input (only if not listing models or getting quote)
    if not args.prompt:
        print("Error: --prompt is required", file=sys.stderr)
        return 2

    if not args.image and not args.video:
        print("Error: Either --image or --video is required", file=sys.stderr)
        return 2

    # Validate model if not skipped
    if not args.no_validate:
        exists, available = validate_model(api_key, args.model, "video")
        if not exists and available:
            print(f"Error: Model '{args.model}' not found or unavailable.", file=sys.stderr)
            print(f"Available video models: {', '.join(available)}", file=sys.stderr)
            return 2

    out_dir = Path(args.out_dir).expanduser() if args.out_dir else default_out_dir("venice-video")
    out_dir.mkdir(parents=True, exist_ok=True)

    # Resolve media URLs
    image_url = None
    video_url = None
    audio_url = None

    try:
        if args.image:
            print(f"Loading image: {args.image}", flush=True)
            image_url = resolve_media_url(args.image)
            if image_url.startswith("data:"):
                print(f"  Encoded as data URL ({len(image_url) // 1024}KB)")

        if args.video:
            print(f"Loading video: {args.video}", flush=True)
            video_url = resolve_media_url(args.video)
            if video_url.startswith("data:"):
                print(f"  Encoded as data URL ({len(video_url) // 1024}KB)")

        if args.audio_url:
            print(f"Loading audio: {args.audio_url}", flush=True)
            audio_url = resolve_media_url(args.audio_url)
            if audio_url.startswith("data:"):
                print(f"  Encoded as data URL ({len(audio_url) // 1024}KB)")

    except FileNotFoundError as e:
        print(f"Error: {e}", file=sys.stderr)
        return 2

    # Determine audio setting
    audio_param = None if args.skip_audio_param else (args.audio if args.audio is not None else True)
    
    # Queue video generation
    print(f"\nQueuing video generation...", flush=True)
    print(f"  Model: {args.model}")
    print(f"  Duration: {args.duration}")
    print(f"  Resolution: {args.resolution}")
    print(f"  Audio: {audio_param if audio_param is not None else '(skipped)'}")
    print(f"  Prompt: {args.prompt[:100]}{'...' if len(args.prompt) > 100 else ''}")

    try:
        queue_result = queue_video(
            api_key=api_key,
            model=args.model,
            prompt=args.prompt,
            duration=args.duration,
            image_url=image_url,
            video_url=video_url,
            negative_prompt=args.negative_prompt,
            aspect_ratio=args.aspect_ratio,
            resolution=args.resolution,
            audio=audio_param,
            audio_url=audio_url,
        )
    except RuntimeError as e:
        print(f"\nError queuing video: {e}", file=sys.stderr)
        return 1

    queue_id = queue_result.get("queue_id")
    if not queue_id:
        print(f"Error: No queue_id in response: {queue_result}", file=sys.stderr)
        return 1

    print(f"\nQueued successfully!", flush=True)
    print(f"  Queue ID: {queue_id}")

    # Poll for completion
    print(f"\nWaiting for video generation (polling every {args.poll_interval}s, timeout {args.timeout}s)...")

    start_time = time.time()
    last_status = None
    last_timing_shown = None

    while True:
        elapsed = time.time() - start_time
        if elapsed > args.timeout:
            print(f"\nTimeout after {args.timeout}s", file=sys.stderr)
            return 1

        try:
            status, video_data, timing_info = retrieve_video(
                api_key=api_key,
                model=args.model,
                queue_id=queue_id,
                delete_on_completion=not args.no_delete,
            )
        except RuntimeError as e:
            print(f"\nError retrieving video: {e}", file=sys.stderr)
            return 1

        # Build status message with timing info
        timing_str = ""
        avg_time = timing_info.get("average_execution_time")
        exec_dur = timing_info.get("execution_duration")
        if avg_time and exec_dur:
            progress_pct = min(100, int((exec_dur / avg_time) * 100))
            timing_str = f" ({exec_dur // 1000}s / ~{avg_time // 1000}s avg, ~{progress_pct}%)"
        elif exec_dur:
            timing_str = f" ({exec_dur // 1000}s elapsed)"

        status_msg = f"{status}{timing_str}"
        if status != last_status or timing_str != last_timing_shown:
            print(f"  [{int(elapsed)}s] Status: {status_msg}")
            last_status = status
            last_timing_shown = timing_str

        if status == "COMPLETED" and video_data:
            # Save video
            timestamp = dt.datetime.now().strftime("%Y%m%d-%H%M%S")
            filename = f"video-{timestamp}.mp4"
            filepath = out_dir / filename
            filepath.write_bytes(video_data)

            # Save metadata
            metadata = {
                "queue_id": queue_id,
                "model": args.model,
                "prompt": args.prompt,
                "duration": args.duration,
                "resolution": args.resolution,
                "audio": audio_param,
                "source_image": args.image,
                "source_video": args.video,
                "generated_at": dt.datetime.now().isoformat(),
            }
            (out_dir / "metadata.json").write_text(
                json.dumps(metadata, indent=2), encoding="utf-8"
            )

            print(f"\nVideo saved: {filepath.as_posix()}")
            print(f"Size: {len(video_data) / 1024 / 1024:.1f}MB")
            
            # Print MEDIA: line for Clawdbot auto-attach
            print_media_line(filepath)
            return 0

        if status == "NOT_FOUND":
            print(f"\nError: Video not found (may have expired)", file=sys.stderr)
            return 1

        if status in ("FAILED", "ERROR", "CANCELLED"):
            print(f"\nVideo generation failed: {status}", file=sys.stderr)
            return 1

        if status not in ("PROCESSING", "QUEUED", "PENDING"):
            print(f"\nUnexpected status: {status}", file=sys.stderr)

        time.sleep(args.poll_interval)


if __name__ == "__main__":
    raise SystemExit(main())
```

### scripts/venice.py

```python
#!/usr/bin/env python3
"""Venice AI CLI — Full platform access: models, chat, embeddings, TTS, transcription."""

import argparse
import base64
import datetime as dt
import json
import os
import sys
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

API_BASE = "https://api.venice.ai/api/v1"
USER_AGENT = "ClawdbotVeniceSkill/1.0"
CLAWDBOT_CONFIG = Path.home() / ".clawdbot" / "clawdbot.json"


# ── Auth ─────────────────────────────────────────────────────────────────────

def get_api_key() -> str | None:
    """Get API key from env or clawdbot config."""
    key = os.environ.get("VENICE_API_KEY", "").strip()
    if key:
        return key
    if CLAWDBOT_CONFIG.exists():
        try:
            cfg = json.loads(CLAWDBOT_CONFIG.read_text())
            for skill_name in ("venice-ai", "venice-ai-media"):
                k = (cfg.get("skills", {}).get("entries", {})
                     .get(skill_name, {}).get("env", {})
                     .get("VENICE_API_KEY", ""))
                if k:
                    return k.strip()
        except (json.JSONDecodeError, OSError):
            pass
    return None


def require_key() -> str:
    key = get_api_key()
    if not key:
        print("Error: VENICE_API_KEY not found.", file=sys.stderr)
        print("Set env var or configure in ~/.clawdbot/clawdbot.json", file=sys.stderr)
        print("Get your key: https://venice.ai/settings/api", file=sys.stderr)
        sys.exit(2)
    return key


# ── HTTP ─────────────────────────────────────────────────────────────────────

def api_request(endpoint: str, method: str = "GET", payload: dict | None = None,
                api_key: str | None = None, timeout: int = 120,
                stream: bool = False, raw_data: bytes | None = None,
                content_type: str | None = None) -> dict | bytes | None:
    """Make request to Venice API. Returns parsed JSON or raw bytes."""
    url = f"{API_BASE}/{endpoint.lstrip('/')}"
    headers = {"User-Agent": USER_AGENT}
    if api_key:
        headers["Authorization"] = f"Bearer {api_key}"

    data = None
    if payload:
        headers["Content-Type"] = "application/json"
        data = json.dumps(payload).encode()
    elif raw_data:
        if content_type:
            headers["Content-Type"] = content_type
        data = raw_data

    req = urllib.request.Request(url, method=method, headers=headers, data=data)
    try:
        resp = urllib.request.urlopen(req, timeout=timeout)
        if stream:
            return _stream_response(resp)
        body = resp.read()
        ct = resp.headers.get("Content-Type", "")

        # Extract useful headers
        extra = {}
        for h in ("x-venice-balance-usd", "x-venice-balance-diem", "x-venice-balance-vcu",
                   "x-ratelimit-remaining-requests", "x-ratelimit-remaining-tokens"):
            v = resp.headers.get(h)
            if v:
                extra[h] = v

        if "application/json" in ct:
            result = json.loads(body)
            if extra:
                result["_venice_headers"] = extra
            return result
        return body
    except urllib.error.HTTPError as e:
        err = e.read().decode("utf-8", errors="replace")
        print(f"Error ({e.code}): {err}", file=sys.stderr)
        sys.exit(1)


def _stream_response(resp):
    """Stream SSE response, printing tokens as they arrive."""
    usage = None
    for line in resp:
        line = line.decode("utf-8", errors="replace").strip()
        if not line or not line.startswith("data: "):
            continue
        data = line[6:]
        if data == "[DONE]":
            break
        try:
            chunk = json.loads(data)
            choices = chunk.get("choices", [])
            if choices:
                delta = choices[0].get("delta", {})
                content = delta.get("content", "")
                if content:
                    print(content, end="", flush=True)
            if chunk.get("usage"):
                usage = chunk["usage"]
        except json.JSONDecodeError:
            pass
    print()  # final newline
    return usage


def multipart_upload(endpoint: str, fields: dict, files: dict,
                     api_key: str, timeout: int = 120) -> dict:
    """Multipart form upload for audio endpoints."""
    import io
    boundary = "----VeniceBoundary" + dt.datetime.now().strftime("%Y%m%d%H%M%S%f")
    body = io.BytesIO()

    for k, v in fields.items():
        body.write(f"--{boundary}\r\n".encode())
        body.write(f'Content-Disposition: form-data; name="{k}"\r\n\r\n'.encode())
        body.write(f"{v}\r\n".encode())

    for k, (filename, filedata, mime) in files.items():
        body.write(f"--{boundary}\r\n".encode())
        body.write(f'Content-Disposition: form-data; name="{k}"; filename="{filename}"\r\n'.encode())
        body.write(f"Content-Type: {mime}\r\n\r\n".encode())
        body.write(filedata)
        body.write(b"\r\n")

    body.write(f"--{boundary}--\r\n".encode())
    raw = body.getvalue()

    url = f"{API_BASE}/{endpoint.lstrip('/')}"
    headers = {
        "User-Agent": USER_AGENT,
        "Authorization": f"Bearer {api_key}",
        "Content-Type": f"multipart/form-data; boundary={boundary}",
    }
    req = urllib.request.Request(url, method="POST", headers=headers, data=raw)
    try:
        resp = urllib.request.urlopen(req, timeout=timeout)
        ct = resp.headers.get("Content-Type", "")
        body = resp.read()
        if "application/json" in ct:
            return json.loads(body)
        return {"_raw": body, "_content_type": ct}
    except urllib.error.HTTPError as e:
        err = e.read().decode("utf-8", errors="replace")
        print(f"Error ({e.code}): {err}", file=sys.stderr)
        sys.exit(1)


# ── Commands ─────────────────────────────────────────────────────────────────

def cmd_models(args):
    """List and filter Venice models."""
    key = require_key()
    types = [t.strip() for t in args.type.split(",")]
    all_models = []
    for t in types:
        data = api_request(f"/models?type={t}", api_key=key, timeout=30)
        models = data.get("data", []) if isinstance(data, dict) else []
        all_models.extend(models)

    if args.filter:
        filt = args.filter.lower()
        all_models = [m for m in all_models if filt in m.get("id", "").lower()
                      or filt in m.get("model_spec", {}).get("description", "").lower()]

    if not all_models:
        print("No models found.")
        return

    print(f"\n{'Model ID':<45} {'Type':<10} {'Status':<12} {'Privacy':<12} {'Info'}")
    print("-" * 120)
    for m in sorted(all_models, key=lambda x: x.get("id", "")):
        mid = m.get("id", "unknown")
        mtype = m.get("type", "?")
        spec = m.get("model_spec", {})

        if spec.get("offline"):
            status = "offline"
        elif spec.get("beta"):
            status = "beta"
        elif spec.get("deprecation", {}).get("date"):
            status = "deprecated"
        else:
            status = "available"

        # Privacy
        privacy = "private" if spec.get("availableForPrivateInference") else "anonymized"

        # Info
        desc = spec.get("description", "")[:40]
        ctx = spec.get("constraints", {}).get("max_context_length")
        ctx_str = f"ctx:{ctx//1000}K" if ctx else ""

        info_parts = [p for p in [desc, ctx_str] if p]
        info = " | ".join(info_parts)

        print(f"{mid:<45} {mtype:<10} {status:<12} {privacy:<12} {info[:50]}")

    print(f"\nTotal: {len(all_models)} models")


def cmd_chat(args):
    """Generate text via chat completions."""
    key = require_key()

    # Build messages
    messages = []
    if args.system:
        messages.append({"role": "system", "content": args.system})

    # Get user content from args or stdin
    if args.prompt:
        user_content = " ".join(args.prompt)
    elif not sys.stdin.isatty():
        user_content = sys.stdin.read().strip()
    else:
        print("Error: provide a prompt or pipe content via stdin", file=sys.stderr)
        sys.exit(1)

    messages.append({"role": "user", "content": user_content})

    # Build payload
    model = args.model or "deepseek-v3.2"
    payload = {
        "model": model,
        "messages": messages,
    }

    if args.stream:
        payload["stream"] = True
    if args.temperature is not None:
        payload["temperature"] = args.temperature
    if args.max_tokens:
        payload["max_tokens"] = args.max_tokens
    if args.json:
        payload["response_format"] = {"type": "json_object"}
    if args.reasoning_effort:
        payload["reasoning_effort"] = args.reasoning_effort

    # Venice-specific parameters
    venice_params = {}
    if args.web_search and args.web_search != "off":
        venice_params["enable_web_search"] = args.web_search
    if args.web_citations:
        venice_params["enable_web_citations"] = True
    if args.web_scrape:
        venice_params["enable_web_scraping"] = True
    if args.no_venice_system_prompt:
        venice_params["include_venice_system_prompt"] = False
    if args.strip_thinking:
        venice_params["strip_thinking_response"] = True
    if args.disable_thinking:
        venice_params["disable_thinking"] = True
        venice_params["strip_thinking_response"] = True
    if args.character:
        venice_params["character_slug"] = args.character

    if venice_params:
        payload["venice_parameters"] = venice_params

    if args.cache_key:
        payload["prompt_cache_key"] = args.cache_key

    # Make request
    if args.stream:
        usage = api_request("/chat/completions", method="POST", payload=payload,
                            api_key=key, stream=True, timeout=args.timeout or 120)
        if args.show_usage and usage:
            _print_usage(usage)
    else:
        resp = api_request("/chat/completions", method="POST", payload=payload,
                           api_key=key, timeout=args.timeout or 120)
        if not resp or not isinstance(resp, dict):
            print("Error: empty response", file=sys.stderr)
            sys.exit(1)

        choices = resp.get("choices", [])
        if choices:
            msg = choices[0].get("message", {})
            content = msg.get("content", "")
            reasoning = msg.get("reasoning_content", "")
            if reasoning and not args.strip_thinking and not args.disable_thinking:
                print(f"<thinking>\n{reasoning}\n</thinking>\n")
            # Client-side strip of <think> tags if requested or thinking disabled
            if (args.strip_thinking or args.disable_thinking) and content:
                import re
                content = re.sub(r"<think>.*?</think>\s*", "", content, flags=re.DOTALL).strip()
            print(content)

        if args.show_usage:
            _print_usage(resp.get("usage", {}))
            headers = resp.get("_venice_headers", {})
            if headers:
                print("\n--- Balance ---", file=sys.stderr)
                for k, v in headers.items():
                    print(f"  {k}: {v}", file=sys.stderr)


def _print_usage(usage: dict):
    """Print token usage stats."""
    if not usage:
        return
    print("\n--- Usage ---", file=sys.stderr)
    print(f"  Prompt tokens:     {usage.get('prompt_tokens', '?')}", file=sys.stderr)
    print(f"  Completion tokens: {usage.get('completion_tokens', '?')}", file=sys.stderr)
    print(f"  Total tokens:      {usage.get('total_tokens', '?')}", file=sys.stderr)
    details = usage.get("prompt_tokens_details", {})
    if details.get("cached_tokens"):
        print(f"  Cached tokens:     {details['cached_tokens']}", file=sys.stderr)


def cmd_embed(args):
    """Generate embeddings."""
    key = require_key()

    texts = list(args.texts) if args.texts else []
    if args.file:
        with open(args.file) as f:
            texts.extend(line.strip() for line in f if line.strip())

    if not texts:
        if not sys.stdin.isatty():
            texts = [line.strip() for line in sys.stdin if line.strip()]
        else:
            print("Error: provide texts as arguments, --file, or via stdin", file=sys.stderr)
            sys.exit(1)

    payload = {
        "model": "text-embedding-bge-m3",
        "input": texts if len(texts) > 1 else texts[0],
    }

    resp = api_request("/embeddings", method="POST", payload=payload, api_key=key)

    if args.output == "json":
        print(json.dumps(resp, indent=2))
    else:
        data = resp.get("data", [])
        for item in data:
            idx = item.get("index", 0)
            emb = item.get("embedding", [])
            print(f"[{idx}] dimension={len(emb)}, first_5={emb[:5]}")
        usage = resp.get("usage", {})
        if usage:
            print(f"\nTokens used: {usage.get('total_tokens', '?')}", file=sys.stderr)


def cmd_tts(args):
    """Text-to-speech generation."""
    key = require_key()

    if args.list_voices:
        _print_tts_voices()
        return

    if not args.text:
        print("Error: provide text to speak", file=sys.stderr)
        sys.exit(1)

    text = " ".join(args.text)
    payload = {
        "model": "tts-kokoro",
        "input": text,
        "voice": args.voice or "af_sky",
    }
    if args.speed:
        payload["speed"] = args.speed

    # TTS returns audio bytes
    resp = api_request("/audio/speech", method="POST", payload=payload,
                       api_key=key, timeout=60)

    if isinstance(resp, bytes):
        out = Path(args.output) if args.output else Path(f"/tmp/venice-tts-{int(dt.datetime.now().timestamp())}.mp3")
        out.write_bytes(resp)
        print(f"Audio saved to: {out}")
        print(f"\nMEDIA: {out.as_posix()}")
    elif isinstance(resp, dict) and "_raw" in resp:
        out = Path(args.output) if args.output else Path(f"/tmp/venice-tts-{int(dt.datetime.now().timestamp())}.mp3")
        out.write_bytes(resp["_raw"])
        print(f"Audio saved to: {out}")
        print(f"\nMEDIA: {out.as_posix()}")
    else:
        print("Unexpected response format", file=sys.stderr)
        print(str(resp)[:500], file=sys.stderr)


def _print_tts_voices():
    """Print available TTS voices."""
    voices = {
        "English (US/UK)": ["af_sky", "af_nova", "af_bella", "af_heart", "af_nicole", "af_sarah",
                            "am_adam", "am_liam", "am_michael", "am_eric",
                            "bf_emma", "bf_isabella", "bf_lily", "bm_daniel", "bm_george", "bm_lewis"],
        "Chinese": ["zf_xiaobei", "zf_xiaoni", "zf_xiaoxiao", "zm_yunjian", "zm_yunxi"],
        "Japanese": ["jf_alpha", "jf_gongitsune", "jm_kumo"],
        "French": ["ff_siwis"],
        "Hindi": ["hf_alpha", "hm_omega"],
        "Italian": ["if_sara", "im_nicola"],
        "Portuguese (BR)": ["pf_dora", "pm_alex"],
        "Spanish": ["ef_dora", "em_alex"],
    }
    print("\nAvailable TTS Voices (tts-kokoro):\n")
    for lang, vs in voices.items():
        print(f"  {lang}:")
        for v in vs:
            print(f"    {v}")
    print("\nPrefix key: a=American, b=British, z=Chinese, j=Japanese, f=female, m=male")


def cmd_transcribe(args):
    """Speech-to-text transcription."""
    key = require_key()

    if args.url:
        # Download audio from URL
        req = urllib.request.Request(args.url, headers={"User-Agent": USER_AGENT})
        resp = urllib.request.urlopen(req, timeout=60)
        audio_data = resp.read()
        filename = args.url.split("/")[-1].split("?")[0] or "audio.wav"
        mime = resp.headers.get("Content-Type", "audio/wav")
    elif args.file:
        fp = Path(args.file)
        if not fp.exists():
            print(f"Error: file not found: {fp}", file=sys.stderr)
            sys.exit(1)
        audio_data = fp.read_bytes()
        filename = fp.name
        suffix = fp.suffix.lower()
        mime_map = {".wav": "audio/wav", ".mp3": "audio/mpeg", ".flac": "audio/flac",
                    ".m4a": "audio/mp4", ".aac": "audio/aac", ".mp4": "video/mp4"}
        mime = mime_map.get(suffix, "application/octet-stream")
    else:
        print("Error: provide --file or --url", file=sys.stderr)
        sys.exit(1)

    fields = {"model": "nvidia/parakeet-tdt-0.6b-v3"}
    if args.timestamps:
        fields["timestamps"] = "true"

    files = {"file": (filename, audio_data, mime)}
    resp = multipart_upload("/audio/transcriptions", fields, files, key, timeout=120)

    if isinstance(resp, dict):
        text = resp.get("text", "")
        if text:
            print(text)
        else:
            print(json.dumps(resp, indent=2))
    else:
        print(resp)


def cmd_balance(args):
    """Check account balance via a minimal inference call."""
    key = require_key()
    # Use a tiny, cheap inference call to get balance headers
    payload = {
        "model": "qwen3-4b",
        "messages": [{"role": "user", "content": "hi"}],
        "max_tokens": 1,
        "venice_parameters": {"disable_thinking": True},
    }
    resp = api_request("/chat/completions", method="POST", payload=payload, api_key=key, timeout=15)
    headers = resp.get("_venice_headers", {}) if isinstance(resp, dict) else {}
    balance_keys = {k: v for k, v in headers.items() if "balance" in k}
    rate_keys = {k: v for k, v in headers.items() if "ratelimit" in k}
    if balance_keys or rate_keys:
        print("Venice Account Balance:")
        for k, v in balance_keys.items():
            label = k.replace("x-venice-balance-", "").upper()
            print(f"  {label}: {v}")
        if rate_keys:
            print("\nRate Limits:")
            for k, v in rate_keys.items():
                label = k.replace("x-ratelimit-remaining-", "Remaining ").replace("-", " ")
                print(f"  {label}: {v}")
    else:
        print("Balance info not available.")
        print("Check your balance at: https://venice.ai/settings/api")


# ── Main ─────────────────────────────────────────────────────────────────────

def main():
    parser = argparse.ArgumentParser(description="Venice AI CLI", prog="venice")
    sub = parser.add_subparsers(dest="command", help="Command")

    # models
    p_models = sub.add_parser("models", help="Browse model catalog")
    p_models.add_argument("--type", default="text", help="Model type(s), comma-separated: text,image,video,audio,embedding")
    p_models.add_argument("--filter", help="Filter models by keyword")

    # chat
    p_chat = sub.add_parser("chat", help="Text generation (chat completions)")
    p_chat.add_argument("prompt", nargs="*", help="Prompt text")
    p_chat.add_argument("--model", "-m", help="Model ID (default: deepseek-v3.2)")
    p_chat.add_argument("--system", "-s", help="System prompt")
    p_chat.add_argument("--stream", action="store_true", help="Stream output")
    p_chat.add_argument("--temperature", "-t", type=float, help="Sampling temperature")
    p_chat.add_argument("--max-tokens", type=int, help="Max output tokens")
    p_chat.add_argument("--json", action="store_true", help="Request JSON output")
    p_chat.add_argument("--web-search", choices=["off", "on", "auto"], help="Enable web search")
    p_chat.add_argument("--web-citations", action="store_true", help="Include web citations")
    p_chat.add_argument("--web-scrape", action="store_true", help="Enable URL scraping")
    p_chat.add_argument("--no-venice-system-prompt", action="store_true", help="Disable Venice system prompts")
    p_chat.add_argument("--character", help="Venice character slug")
    p_chat.add_argument("--reasoning-effort", choices=["low", "medium", "high"], help="Reasoning effort level")
    p_chat.add_argument("--strip-thinking", action="store_true", help="Strip thinking blocks from output")
    p_chat.add_argument("--disable-thinking", action="store_true", help="Disable reasoning entirely")
    p_chat.add_argument("--cache-key", help="Prompt cache routing key")
    p_chat.add_argument("--show-usage", action="store_true", help="Show token usage stats")
    p_chat.add_argument("--timeout", type=int, help="Request timeout in seconds")

    # embed
    p_embed = sub.add_parser("embed", help="Generate embeddings")
    p_embed.add_argument("texts", nargs="*", help="Texts to embed")
    p_embed.add_argument("--file", help="File with texts (one per line)")
    p_embed.add_argument("--output", choices=["summary", "json"], default="summary", help="Output format")

    # tts
    p_tts = sub.add_parser("tts", help="Text-to-speech")
    p_tts.add_argument("text", nargs="*", help="Text to speak")
    p_tts.add_argument("--voice", help="Voice ID (default: af_sky)")
    p_tts.add_argument("--speed", type=float, help="Speed multiplier")
    p_tts.add_argument("--output", "-o", help="Output file path")
    p_tts.add_argument("--list-voices", action="store_true", help="List available voices")

    # transcribe
    p_trans = sub.add_parser("transcribe", help="Speech-to-text")
    p_trans.add_argument("file", nargs="?", help="Audio file path")
    p_trans.add_argument("--url", help="Audio URL")
    p_trans.add_argument("--timestamps", action="store_true", help="Include word timestamps")

    # balance
    sub.add_parser("balance", help="Check account balance")

    args = parser.parse_args()

    if not args.command:
        parser.print_help()
        sys.exit(0)

    cmds = {
        "models": cmd_models,
        "chat": cmd_chat,
        "embed": cmd_embed,
        "tts": cmd_tts,
        "transcribe": cmd_transcribe,
        "balance": cmd_balance,
    }
    cmds[args.command](args)


if __name__ == "__main__":
    main()
```

### scripts/venice_common.py

```python
"""Shared utilities for Venice AI scripts."""

import base64
import datetime as dt
import json
import os
import sys
import urllib.error
import urllib.request
from pathlib import Path

CLAWDBOT_CONFIG_PATH = Path.home() / ".clawdbot" / "clawdbot.json"
USER_AGENT = "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36"
API_BASE = "https://api.venice.ai/api/v1"


def get_api_key() -> str | None:
    """
    Get API key from multiple sources in order:
    1. VENICE_API_KEY environment variable
    2. ~/.clawdbot/clawdbot.json at skills.entries.venice-ai.env.VENICE_API_KEY
       (also checks venice-ai-media for backward compatibility)
    """
    api_key = os.environ.get("VENICE_API_KEY", "").strip()
    if api_key:
        return api_key

    if CLAWDBOT_CONFIG_PATH.exists():
        try:
            config = json.loads(CLAWDBOT_CONFIG_PATH.read_text(encoding="utf-8"))
            # Check both skill names for backward compatibility
            for skill_name in ("venice-ai", "venice-ai-media"):
                api_key = (
                    config.get("skills", {})
                    .get("entries", {})
                    .get(skill_name, {})
                    .get("env", {})
                    .get("VENICE_API_KEY", "")
                )
                if api_key:
                    return api_key.strip()
        except (json.JSONDecodeError, OSError):
            pass

    return None


def require_api_key() -> str:
    """Get API key or exit with error."""
    api_key = get_api_key()
    if not api_key:
        print("Error: VENICE_API_KEY not found", file=sys.stderr)
        print("Set VENICE_API_KEY env var or configure in ~/.clawdbot/clawdbot.json", file=sys.stderr)
        print("Get your API key at: https://venice.ai/settings/api", file=sys.stderr)
        sys.exit(2)
    return api_key


def make_request(
    endpoint: str,
    method: str = "GET",
    data: bytes | None = None,
    headers: dict | None = None,
    timeout: int = 120,
) -> bytes:
    """Make HTTP request to Venice API with proper headers."""
    url = f"{API_BASE}/{endpoint.lstrip('/')}"
    
    req_headers = {
        "User-Agent": USER_AGENT,
    }
    if headers:
        req_headers.update(headers)

    req = urllib.request.Request(url, method=method, headers=req_headers, data=data)

    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            return resp.read()
    except urllib.error.HTTPError as e:
        error_body = e.read().decode("utf-8", errors="replace")
        raise RuntimeError(f"Venice API error ({e.code}): {error_body}") from e


def api_json(
    endpoint: str,
    method: str = "GET",
    payload: dict | None = None,
    api_key: str | None = None,
    timeout: int = 120,
) -> dict:
    """Make JSON request to Venice API."""
    headers = {"Authorization": f"Bearer {api_key}"} if api_key else {}
    
    if payload:
        headers["Content-Type"] = "application/json"
        data = json.dumps(payload).encode("utf-8")
    else:
        data = None

    resp = make_request(endpoint, method, data, headers, timeout)
    return json.loads(resp.decode("utf-8"))


def list_models(api_key: str, model_type: str = "image") -> list[dict]:
    """Fetch available models from Venice API."""
    data = api_json(f"/models?type={model_type}", api_key=api_key, timeout=30)
    return data.get("data", [])


def print_models(models: list[dict]) -> None:
    """Print models in a formatted table with detailed info."""
    if not models:
        print("No models found.")
        return

    print(f"\n{'Model ID':<35} {'Status':<12} {'Info'}")
    print("-" * 100)
    for m in models:
        model_id = m.get("id", "unknown")
        model_type = m.get("type", "")
        spec = m.get("model_spec", {})
        
        # Determine status from model_spec fields
        if spec.get("offline", False):
            status = "offline"
        elif spec.get("beta", False):
            status = "beta"
        else:
            status = "available"
        
        # Check for deprecation warning
        deprecation = spec.get("deprecation", {})
        if deprecation.get("date"):
            status = "deprecated"
        
        # Build info string based on model type
        info_parts = []
        
        # Description
        desc = spec.get("description", "")
        if desc:
            info_parts.append(desc[:40])
        
        # Model-specific details
        constraints = spec.get("constraints", {})
        
        if model_type == "image":
            # Show resolutions if available
            resolutions = constraints.get("resolutions", [])
            if resolutions:
                info_parts.append(f"res: {'/'.join(resolutions)}")
        
        elif model_type == "video":
            # Show durations and type
            durations = constraints.get("durations", [])
            video_type = constraints.get("model_type", "")
            if video_type:
                info_parts.append(video_type)
            if durations:
                info_parts.append(f"dur: {'/'.join(durations)}")
        
        # Deprecation notice
        if deprecation.get("date"):
            info_parts.insert(0, f"[EOL {deprecation['date'][:10]}]")
        
        info = " | ".join(info_parts) if info_parts else ""
        print(f"{model_id:<35} {status:<12} {info[:55]}")
    
    print()
    print(f"Total: {len(models)} models")


def validate_model(api_key: str, model: str, model_type: str = "image") -> tuple[bool, list[str]]:
    """Check if model exists and is available. Returns (exists, list_of_available_models)."""
    try:
        models = list_models(api_key, model_type)
        # Model is available if it exists and is not offline
        available = [
            m.get("id") for m in models 
            if not m.get("model_spec", {}).get("offline", False)
        ]
        return model in available, available
    except RuntimeError:
        return True, []


def print_media_line(filepath: Path) -> None:
    """Print MEDIA: line for Clawdbot auto-attach."""
    print(f"\nMEDIA: {filepath.as_posix()}")


def get_mime_type(filename: str) -> str:
    """Get MIME type from filename."""
    suffix = Path(filename).suffix.lower()
    return {
        ".jpg": "image/jpeg",
        ".jpeg": "image/jpeg",
        ".png": "image/png",
        ".webp": "image/webp",
        ".gif": "image/gif",
        ".bmp": "image/bmp",
        ".tiff": "image/tiff",
        ".tif": "image/tiff",
    }.get(suffix, "application/octet-stream")


def default_out_dir(prefix: str = "venice") -> Path:
    """Create timestamped output directory."""
    now = dt.datetime.now().strftime("%Y-%m-%d-%H-%M-%S")
    base = Path("./tmp")
    base.mkdir(parents=True, exist_ok=True)
    return base / f"{prefix}-{now}"


def file_to_data_url(filepath: Path) -> str:
    """Convert local file to data URL."""
    suffix = filepath.suffix.lower()
    mime_types = {
        ".jpg": "image/jpeg",
        ".jpeg": "image/jpeg",
        ".png": "image/png",
        ".webp": "image/webp",
        ".gif": "image/gif",
        ".mp4": "video/mp4",
        ".mov": "video/quicktime",
        ".webm": "video/webm",
        ".wav": "audio/wav",
        ".mp3": "audio/mpeg",
    }
    mime = mime_types.get(suffix, "application/octet-stream")
    data = filepath.read_bytes()
    b64 = base64.b64encode(data).decode("ascii")
    return f"data:{mime};base64,{b64}"
```

