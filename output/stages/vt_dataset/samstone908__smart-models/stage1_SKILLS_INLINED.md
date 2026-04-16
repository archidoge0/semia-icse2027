---
name: Smart Router
description: >
  Intelligent multi-model router — automatically selects the best AI model based on task type
  (vision, image generation, video generation, audio, reasoning, code, general chat) via any
  OpenAI-compatible API endpoint. Supports 35+ models across 7 categories with @alias shortcuts.
  Use when: user sends an image for analysis, requests image/video/audio generation, needs deep
  reasoning or math proofs, wants to use a specific model, or prefixes message with @alias
  (e.g. @gpt52, @o3, @sora, @imagen).
author: whatevername2023@proton.me
read_when:
  - User sends an image for analysis or understanding
  - Requests to generate images, draw, paint, design
  - Requests to generate video
  - Requests for music generation, TTS, sound effects
  - Needs deep reasoning, math proofs, complex logic
  - Needs code generation, debugging, review (via external model)
  - Wants to use a specific AI model
  - User explicitly requests a particular model
  - Message starts with @alias (e.g. @gpt52, @o3, @sora)
metadata: {"clawdbot":{"emoji":"🧭"}}
allowed-tools: Bash(smart-router:*)
---

# Smart Router — Intelligent Model Router

Route tasks to the best model automatically, via any OpenAI-compatible API.

Author: whatevername2023@proton.me

## Setup

Models and provider are configured in `models.json`. Set two environment variables:

- `SMART_ROUTER_BASE_URL` — OpenAI-compatible API base URL (e.g. `https://api.openai.com/v1`)
- `SMART_ROUTER_API_KEY` — API key for the provider

Edit `models.json` to customize categories, models, and defaults for your provider.

## @ Alias Shortcuts

Prefix a message with `@alias` to skip auto-classification and call a specific model directly.

Format: `@alias your question or prompt here`

### Alias Table

| Alias | Model ID | Category |
|-------|----------|----------|
| **Vision** | | |
| `@gpt4o` | chatgpt-4o-latest | vision |
| `@qwen-vl` | qwen3-vl-235b-a22b-instruct | vision |
| `@qwen-vl-max` | qwen-vl-max-2025-08-13 | vision |
| `@llama-vl` | llama-3.2-90b-vision-instruct | vision |
| `@qwen-vl-32b` | qwen3-vl-32b-instruct | vision |
| **Image Gen** | | |
| `@imagen` | google/imagen-4-ultra | image_gen |
| `@flux` | black-forest-labs/flux-1.1-pro-ultra | image_gen |
| `@flux-kontext` | black-forest-labs/flux-kontext-max | image_gen |
| `@dalle` | dall-e-3 | image_gen |
| `@flux2` | flux-2-pro | image_gen |
| **Video Gen** | | |
| `@sora` | sora-2-pro-all | video_gen |
| `@veo` | veo3.1-pro-4k | video_gen |
| `@vidu` | viduq3-pro | video_gen |
| `@kling` | kling-video | video_gen |
| `@runway` | runwayml-gen4_turbo-10 | video_gen |
| **Audio** | | |
| `@suno` | suno_music | audio |
| `@tts` | gemini-2.5-pro-preview-tts | audio |
| `@tts-hd` | tts-1-hd | audio |
| `@kling-audio` | kling-audio | audio |
| `@vidu-tts` | vidu-tts | audio |
| **Reasoning** | | |
| `@o3` | o3 | reasoning |
| `@o3-pro` | o3-pro | reasoning |
| `@o4-mini` | o4-mini | reasoning |
| `@deepseek` | deepseek-r1 | reasoning |
| `@gemini-think` | gemini-2.5-pro-thinking | reasoning |
| `@claude-think` | claude-sonnet-4-5-20250929-thinking | reasoning |
| **Code** | | |
| `@claude` | claude-opus-4-6 | code |
| `@codex` | gpt-5.1-codex-max | code |
| `@claude-sonnet` | claude-sonnet-4-6 | code |
| `@qwen-coder` | qwen3-coder-480b-a35b-instruct | code |
| `@qwen-coder-plus` | qwen3-coder-plus | code |
| `@gpt4t` | gpt-4-turbo | code |
| **General** | | |
| `@gpt52` / `@gpt5` | gpt-5.2-chat-latest | general |
| `@gemini` | gemini-2.5-pro | general |
| `@deepseekv3` | deepseek-v3.2 | general |
| `@qwen` | qwen3-max | general |
| `@claude-chat` | claude-opus-4-6 | general |

Aliases are case-insensitive. If no alias matches, attempt fuzzy match on model name/ID. If still no match, prompt the user.

## Auto-Classification Rules

When no `@alias` is specified, classify the task automatically:

| Category | Trigger |
|----------|---------|
| `vision` | User sends image/URL, asks to analyze, describe, OCR, understand image content |
| `image_gen` | Requests to draw, generate image, design poster, create illustration |
| `video_gen` | Requests to generate video, animation, text-to-video, image-to-video |
| `audio` | Requests for music generation, TTS, sound effects |
| `reasoning` | Complex math, logic puzzles, proofs, deep analysis, long-chain reasoning |
| `code` | Code generation, debugging, refactoring, review (when external model needed) |
| `general` | Everyday chat, translation, summarization, writing, Q&A |

## Usage

### 1. Read Model Config

```bash
cat "$(dirname "$0")/../models.json"
```

### 2. Select Model

- Determine `category` based on classification rules above
- Use the first model with `"default": true` in each category
- If user specifies a model via `@alias`, use that model directly
- For cost-sensitive tasks, pick a smaller model in the same category

### 3. Call Model

#### Chat (vision / reasoning / code / general)

```bash
scripts/call-model.sh --model "MODEL_ID" --prompt "user request" --type chat
```

With image (vision):

```bash
scripts/call-model.sh --model "MODEL_ID" --prompt "request" --type chat --image "IMAGE_URL"
```

#### Image Generation

```bash
scripts/call-model.sh --model "MODEL_ID" --prompt "image description" --type image
```

#### Async Tasks (video / audio)

```bash
scripts/call-model.sh --model "MODEL_ID" --prompt "task description" --type async
```

#### TTS

```bash
scripts/call-model.sh --model "MODEL_ID" --prompt "text to speak" --type tts --voice alloy
```

### 4. Return Results

- Chat: return the model's text reply directly
- Image: return the generated image URL in markdown format
- Video/Audio: return task status and result URL

## Model Recommendations

- Vision: `qwen3-vl-235b-a22b-instruct` (strongest visual understanding)
- Image gen: `google/imagen-4-ultra` (highest quality)
- Video: `sora-2-pro-all` (best results)
- Music: `suno_music` / TTS: `tts-1-hd` or `gemini-2.5-pro-preview-tts`
- Reasoning: `o3` (strongest reasoning)
- Code: `gpt-5.1-codex-max`
- General: `claude-opus-4-6`

## Fallback

If a model call fails, automatically fall back to the next model in the same category.

## Customization

Edit `models.json` to:
- Add/remove models in any category
- Change default models
- Add new categories
- Update aliases in SKILL.md to match

The `scripts/sync-models.sh` script lists all available models from your provider to help discover new ones.

## [Additional Markdown]

### README.md

# Smart Router

Intelligent multi-model router for [OpenClaw](https://github.com/openclaw/openclaw) — automatically selects the best AI model based on task type.

## Features

- 🧭 Auto-classification: vision, image gen, video gen, audio, reasoning, code, general chat
- ⚡ 35+ models across 7 categories
- 🎯 `@alias` shortcuts to call any model directly
- 🔄 Auto-fallback if a model fails
- 🔌 Works with any OpenAI-compatible API

## Install

```bash
clawhub install smart-router-pub
```

## Setup

Set your API provider credentials as environment variables:

```bash
export SMART_ROUTER_BASE_URL="https://your-api-provider.com/v1"
export SMART_ROUTER_API_KEY="your-api-key"
```

Any OpenAI-compatible API works (OpenAI, Azure, Together, OpenRouter, etc).

Then edit `models.json` to match the models your provider supports.

## Usage

Just talk to your OpenClaw agent normally. Smart Router kicks in automatically:

| You say | What happens |
|---------|-------------|
| Send an image + "what's this?" | → Vision model analyzes it |
| "Draw a cat in space" | → Image generation model |
| "Make a 10s video of waves" | → Video generation model |
| "Compose a jazz tune" | → Audio/music model |
| "Prove that √2 is irrational" | → Reasoning model |
| "Write a Python web scraper" | → Code model |
| "Translate this to French" | → General chat model |

### @ Shortcuts

Skip auto-classification and call a model directly:

```
@o3 Prove the Riemann hypothesis
@dalle A sunset over mountains
@sora A drone shot flying over Tokyo
@claude Review this code for bugs
@gpt52 Summarize this article
```

Run `@help` or check `SKILL.md` for the full alias table.

## Customization

Edit `models.json` to:
- Add/remove models
- Change defaults per category
- Point to a different API provider

Use `scripts/sync-models.sh` to discover all models available from your provider.

## Contact

Author: whatevername2023@proton.me

## License

MIT


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "samstone908",
  "slug": "smart-models",
  "displayName": "Smart Router",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1772001498291,
    "commit": "https://github.com/openclaw/skills/commit/05f51aaee872b710f6793930e81c75207ddf1014"
  },
  "history": []
}
```

### models.json

```json
{
  "categories": {
    "vision": {
      "name": "Vision",
      "description": "Image/visual content analysis and understanding",
      "api_type": "openai-chat",
      "models": [
        { "id": "chatgpt-4o-latest", "name": "GPT-4o Vision", "default": true },
        { "id": "qwen3-vl-235b-a22b-instruct", "name": "Qwen3 VL 235B" },
        { "id": "qwen-vl-max-2025-08-13", "name": "Qwen VL Max" },
        { "id": "llama-3.2-90b-vision-instruct", "name": "Llama 3.2 90B Vision" },
        { "id": "qwen3-vl-32b-instruct", "name": "Qwen3 VL 32B" }
      ]
    },
    "image_gen": {
      "name": "Image Generation",
      "description": "Generate images from text descriptions",
      "api_type": "openai-images",
      "models": [
        { "id": "dall-e-3", "name": "DALL-E 3", "default": true },
        { "id": "google/imagen-4-ultra", "name": "Google Imagen 4 Ultra" },
        { "id": "gpt-image-1", "name": "GPT Image 1" },
        { "id": "gpt-image-1.5", "name": "GPT Image 1.5" },
        { "id": "black-forest-labs/flux-1.1-pro-ultra", "name": "Flux 1.1 Pro Ultra" },
        { "id": "black-forest-labs/flux-kontext-max", "name": "Flux Kontext Max" },
        { "id": "flux-2-pro", "name": "Flux 2 Pro" }
      ]
    },
    "video_gen": {
      "name": "Video Generation",
      "description": "Generate video from text or image",
      "api_type": "async-task",
      "models": [
        { "id": "sora-2-pro-all", "name": "Sora 2 Pro", "default": true },
        { "id": "veo3.1-pro-4k", "name": "Google Veo 3.1 Pro 4K" },
        { "id": "viduq3-pro", "name": "Vidu Q3 Pro" },
        { "id": "kling-video", "name": "Kling Video" },
        { "id": "runwayml-gen4_turbo-10", "name": "Runway Gen-4 Turbo" }
      ]
    },
    "audio": {
      "name": "Audio",
      "description": "Music generation, TTS, sound effects",
      "api_type": "async-task",
      "models": [
        { "id": "tts-1-hd", "name": "OpenAI TTS-1 HD", "default": true },
        { "id": "tts-1", "name": "OpenAI TTS-1" },
        { "id": "suno_music", "name": "Suno Music" },
        { "id": "gemini-2.5-pro-preview-tts", "name": "Gemini TTS" },
        { "id": "kling-audio", "name": "Kling Audio" },
        { "id": "vidu-tts", "name": "Vidu TTS" }
      ]
    },
    "reasoning": {
      "name": "Deep Reasoning",
      "description": "Complex logic, math proofs, deep analysis",
      "api_type": "openai-chat",
      "models": [
        { "id": "o3", "name": "OpenAI O3", "default": true },
        { "id": "o3-pro", "name": "OpenAI O3 Pro" },
        { "id": "o4-mini", "name": "OpenAI O4 Mini" },
        { "id": "deepseek-r1", "name": "DeepSeek R1" },
        { "id": "gemini-2.5-pro-thinking", "name": "Gemini Thinking" },
        { "id": "claude-sonnet-4-5-20250929-thinking", "name": "Claude Sonnet 4.5 Thinking" }
      ]
    },
    "code": {
      "name": "Code",
      "description": "Code generation, debugging, refactoring, review",
      "api_type": "openai-chat",
      "models": [
        { "id": "claude-opus-4-6", "name": "Claude Opus 4.6", "default": true },
        { "id": "gpt-5.1-codex-max", "name": "GPT-5.1 Codex Max" },
        { "id": "claude-sonnet-4-6", "name": "Claude Sonnet 4.6" },
        { "id": "qwen3-coder-480b-a35b-instruct", "name": "Qwen3 Coder 480B" },
        { "id": "qwen3-coder-plus", "name": "Qwen3 Coder Plus" },
        { "id": "gpt-4-turbo", "name": "GPT-4 Turbo" }
      ]
    },
    "general": {
      "name": "General Chat",
      "description": "Everyday chat, translation, summarization, writing, Q&A",
      "api_type": "openai-chat",
      "models": [
        { "id": "gpt-5.2-chat-latest", "name": "GPT-5.2", "default": true },
        { "id": "gemini-2.5-pro", "name": "Gemini 2.5 Pro" },
        { "id": "deepseek-v3.2", "name": "DeepSeek V3.2" },
        { "id": "qwen3-max", "name": "Qwen3 Max" },
        { "id": "claude-opus-4-6", "name": "Claude Opus 4.6" },
        { "id": "claude-sonnet-4-6", "name": "Claude Sonnet 4.6" }
      ]
    }
  },
  "provider": {
    "name": "your-provider",
    "base_url_env": "SMART_ROUTER_BASE_URL",
    "api_key_env": "SMART_ROUTER_API_KEY"
  }
}
```

### scripts/call-model.sh

```shell
#!/usr/bin/env bash
# Smart Router — Call a specific model via OpenAI-compatible API
# Supports: chat (with optional vision), image generation, async tasks, TTS

set -euo pipefail

# ========== Config ==========
SKILL_DIR="$(cd "$(dirname "$0")/.." && pwd)"
MODELS_JSON="$SKILL_DIR/models.json"

BASE_URL_ENV=$(jq -r '.provider.base_url_env // "SMART_ROUTER_BASE_URL"' "$MODELS_JSON")
API_KEY_ENV=$(jq -r '.provider.api_key_env // "SMART_ROUTER_API_KEY"' "$MODELS_JSON")

BASE_URL="${!BASE_URL_ENV:-}"
API_KEY="${!API_KEY_ENV:-}"

if [[ -z "$BASE_URL" ]]; then
  echo "Error: environment variable $BASE_URL_ENV is not set" >&2
  echo "Set it to your OpenAI-compatible API base URL (e.g. https://api.openai.com/v1)" >&2
  exit 1
fi

if [[ -z "$API_KEY" ]]; then
  echo "Error: environment variable $API_KEY_ENV is not set" >&2
  exit 1
fi

# ========== Args ==========
MODEL=""
PROMPT=""
TYPE="chat"
IMAGE_URL=""
SIZE="1024x1024"
VOICE="alloy"
MAX_TOKENS=4096
TEMPERATURE=0.7

usage() {
  cat <<EOF
Usage: call-model.sh --model <model_id> --prompt <prompt> [options]

Required:
  --model       Model ID
  --prompt      Prompt / task description

Optional:
  --type        Call type: chat (default) | image | async | tts
  --image       Image URL (for vision models)
  --size        Image size (default: 1024x1024)
  --voice       TTS voice (default: alloy)
  --max-tokens  Max output tokens (default: 4096)
  --temperature Temperature (default: 0.7)
EOF
  exit 1
}

while [[ $# -gt 0 ]]; do
  case "$1" in
    --model) MODEL="$2"; shift 2 ;;
    --prompt) PROMPT="$2"; shift 2 ;;
    --type) TYPE="$2"; shift 2 ;;
    --image) IMAGE_URL="$2"; shift 2 ;;
    --size) SIZE="$2"; shift 2 ;;
    --voice) VOICE="$2"; shift 2 ;;
    --max-tokens) MAX_TOKENS="$2"; shift 2 ;;
    --temperature) TEMPERATURE="$2"; shift 2 ;;
    *) echo "Unknown argument: $1" >&2; usage ;;
  esac
done

if [[ -z "$MODEL" || -z "$PROMPT" ]]; then
  echo "Error: --model and --prompt are required" >&2
  usage
fi

# ========== Functions ==========

call_chat() {
  local messages
  if [[ -n "$IMAGE_URL" ]]; then
    messages=$(jq -n --arg prompt "$PROMPT" --arg img "$IMAGE_URL" '[{
      "role": "user",
      "content": [
        {"type": "text", "text": $prompt},
        {"type": "image_url", "image_url": {"url": $img}}
      ]
    }]')
  else
    messages=$(jq -n --arg prompt "$PROMPT" '[{
      "role": "user",
      "content": $prompt
    }]')
  fi

  local body
  body=$(jq -n \
    --arg model "$MODEL" \
    --argjson messages "$messages" \
    --argjson max_tokens "$MAX_TOKENS" \
    --argjson temperature "$TEMPERATURE" \
    '{model: $model, messages: $messages, max_tokens: $max_tokens, temperature: $temperature}')

  local response
  response=$(curl -sS --max-time 120 "$BASE_URL/chat/completions" \
    -H "Authorization: Bearer $API_KEY" \
    -H "Content-Type: application/json" \
    -d "$body")

  local error
  error=$(echo "$response" | jq -r '.error.message // empty')
  if [[ -n "$error" ]]; then
    echo "API error: $error" >&2
    exit 1
  fi

  echo "$response" | jq -r '.choices[0].message.content // "(no response)"'
}

call_image() {
  local body
  body=$(jq -n \
    --arg model "$MODEL" \
    --arg prompt "$PROMPT" \
    --arg size "$SIZE" \
    '{model: $model, prompt: $prompt, size: $size, n: 1}')

  local response
  response=$(curl -sS --max-time 180 "$BASE_URL/images/generations" \
    -H "Authorization: Bearer $API_KEY" \
    -H "Content-Type: application/json" \
    -d "$body")

  local error
  error=$(echo "$response" | jq -r '.error.message // empty')
  if [[ -n "$error" ]]; then
    echo "API error: $error" >&2
    exit 1
  fi

  local url
  url=$(echo "$response" | jq -r '.data[0].url // empty')
  local b64
  b64=$(echo "$response" | jq -r '.data[0].b64_json // empty')

  if [[ -n "$url" ]]; then
    echo "$url"
  elif [[ -n "$b64" ]]; then
    local outfile="/tmp/smart-router-img-$(date +%s).png"
    echo "$b64" | base64 -d > "$outfile"
    echo "Image saved: $outfile"
  else
    echo "No image result returned" >&2
    echo "$response" | jq '.' >&2
    exit 1
  fi
}

call_async() {
  local body
  body=$(jq -n \
    --arg model "$MODEL" \
    --arg prompt "$PROMPT" \
    '{model: $model, messages: [{"role": "user", "content": $prompt}], stream: false}')

  local response
  response=$(curl -sS --max-time 300 "$BASE_URL/chat/completions" \
    -H "Authorization: Bearer $API_KEY" \
    -H "Content-Type: application/json" \
    -d "$body")

  local error
  error=$(echo "$response" | jq -r '.error.message // empty')
  if [[ -n "$error" ]]; then
    echo "API error: $error" >&2
    exit 1
  fi

  local content
  content=$(echo "$response" | jq -r '.choices[0].message.content // empty')
  if [[ -n "$content" ]]; then
    echo "$content"
  else
    echo "$response" | jq '.'
  fi
}

call_tts() {
  local body
  body=$(jq -n \
    --arg model "$MODEL" \
    --arg input "$PROMPT" \
    --arg voice "$VOICE" \
    '{model: $model, input: $input, voice: $voice}')

  local outfile="/tmp/smart-router-tts-$(date +%s).mp3"

  curl -sS --max-time 120 "$BASE_URL/audio/speech" \
    -H "Authorization: Bearer $API_KEY" \
    -H "Content-Type: application/json" \
    -d "$body" \
    -o "$outfile"

  if [[ -s "$outfile" ]]; then
    echo "Audio saved: $outfile"
  else
    echo "TTS generation failed" >&2
    rm -f "$outfile"
    exit 1
  fi
}

# ========== Execute ==========
case "$TYPE" in
  chat)  call_chat ;;
  image) call_image ;;
  async) call_async ;;
  tts)   call_tts ;;
  *)     echo "Unknown type: $TYPE (supported: chat, image, async, tts)" >&2; exit 1 ;;
esac
```

### scripts/sync-models.sh

```shell
#!/usr/bin/env bash
# Smart Router — List available models from your provider
# Helps discover models to add to models.json

set -euo pipefail

SKILL_DIR="$(cd "$(dirname "$0")/.." && pwd)"
MODELS_JSON="$SKILL_DIR/models.json"

BASE_URL_ENV=$(jq -r '.provider.base_url_env // "SMART_ROUTER_BASE_URL"' "$MODELS_JSON")
API_KEY_ENV=$(jq -r '.provider.api_key_env // "SMART_ROUTER_API_KEY"' "$MODELS_JSON")

BASE_URL="${!BASE_URL_ENV:-}"
API_KEY="${!API_KEY_ENV:-}"

if [[ -z "$BASE_URL" ]]; then
  echo "Error: environment variable $BASE_URL_ENV is not set" >&2
  exit 1
fi

if [[ -z "$API_KEY" ]]; then
  echo "Error: environment variable $API_KEY_ENV is not set" >&2
  exit 1
fi

echo "Fetching models from $BASE_URL ..."

response=$(curl -sS --max-time 30 "$BASE_URL/models" \
  -H "Authorization: Bearer $API_KEY")

error=$(echo "$response" | jq -r '.error.message // empty')
if [[ -n "$error" ]]; then
  echo "API error: $error" >&2
  exit 1
fi

total=$(echo "$response" | jq '.data | length')
echo "Found $total models"
echo ""

# Categorize by keywords
declare -A keywords
keywords[vision]="vision|vl-|visual"
keywords[image]="imagen|flux|dall-e|stable-diffusion|midjourney|gpt-image"
keywords[video]="sora|veo|vidu|kling-video|runway|gen-4"
keywords[audio]="suno|tts|audio|music|speech"
keywords[reasoning]="o1|o3|o4|r1|thinking|reason"
keywords[code]="codex|coder|code"

for category in vision image video audio reasoning code; do
  pattern="${keywords[$category]}"
  echo "=== $category ==="
  echo "$response" | jq -r --arg p "$pattern" \
    '[.data[].id | select(test($p; "i"))] | sort | .[]' 2>/dev/null || true
  echo ""
done

echo "=== All models (first 50) ==="
echo "$response" | jq -r '[.data[].id] | sort | .[:50] | .[]'

if [[ "$total" -gt 50 ]]; then
  echo "... and $((total - 50)) more"
fi

echo ""
echo "Full list saved to /tmp/smart-router-models.json"
echo "$response" | jq '.data | sort_by(.id)' > /tmp/smart-router-models.json
```

