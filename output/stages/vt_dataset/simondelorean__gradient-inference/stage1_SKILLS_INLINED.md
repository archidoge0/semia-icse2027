---
name: gradient-inference
description: >
  Community skill (unofficial) for DigitalOcean Gradient AI Serverless Inference.
  Discover available models and pricing, run chat completions or the Responses API
  with prompt caching, and generate images. OpenAI-compatible.
files: ["scripts/*"]
homepage: https://github.com/Rogue-Iteration/TheBigClaw
metadata:
  clawdbot:
    emoji: "🧠"
    primaryEnv: GRADIENT_API_KEY
    requires:
      env:
        - GRADIENT_API_KEY
      bins:
        - python3
      pip:
        - requests>=2.31.0
        - beautifulsoup4>=4.12.0
  author: Rogue Iteration
  version: "0.1.3"
  tags: ["digitalocean", "gradient-ai", "inferencing", "llm", "chat-completions", "image-generation"]
---

# 🦞 Gradient AI — Serverless Inference

> ⚠️ **This is an unofficial community skill**, not maintained by DigitalOcean. Use at your own risk.

> *"Why manage GPUs when the ocean provides?" — ancient lobster proverb*

Use DigitalOcean's [Gradient Serverless Inference](https://docs.digitalocean.com/products/gradient-ai-platform/how-to/use-serverless-inference/) to call large language models without managing infrastructure. The API is **OpenAI-compatible**, so standard SDKs and patterns work — just point at `https://inference.do-ai.run/v1` and swim.

## Authentication

All requests need a **Model Access Key** in the `Authorization: Bearer` header.

```bash
export GRADIENT_API_KEY="your-model-access-key"
```

**Where to get one:** [DigitalOcean Console](https://cloud.digitalocean.com) → Gradient AI → Model Access Keys → Create Key.

📖 *[Full auth docs](https://docs.digitalocean.com/products/gradient-ai-platform/how-to/use-serverless-inference/#create-a-model-access-key)*

---

## Tools

### 🔍 List Available Models

Window-shop for LLMs before you swipe the card.

```bash
python3 gradient_models.py                    # Pretty table
python3 gradient_models.py --json             # Machine-readable
python3 gradient_models.py --filter "llama"   # Search by name
```

Use this before hardcoding model IDs — models are added and deprecated over time.

**Direct API call:**
```bash
curl -s https://inference.do-ai.run/v1/models \
  -H "Authorization: Bearer $GRADIENT_API_KEY" | python3 -m json.tool
```

📖 *[Models reference](https://docs.digitalocean.com/products/gradient-ai-platform/details/models/)*

---

### 💬 Chat Completions

The classic. Send structured messages (system/user/assistant roles), get a response. OpenAI-compatible, so you probably already know how this works.

```bash
python3 gradient_chat.py \
  --model "openai-gpt-oss-120b" \
  --system "You are a helpful assistant." \
  --prompt "Explain serverless inference in one paragraph."

# Different model
python3 gradient_chat.py \
  --model "llama3.3-70b-instruct" \
  --prompt "Write a haiku about cloud computing."
```

**Direct API call:**
```bash
curl -s https://inference.do-ai.run/v1/chat/completions \
  -H "Authorization: Bearer $GRADIENT_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "openai-gpt-oss-120b",
    "messages": [
      {"role": "system", "content": "You are a helpful assistant."},
      {"role": "user", "content": "Hello!"}
    ],
    "temperature": 0.7,
    "max_tokens": 1000
  }'
```

📖 *[Chat Completions docs](https://docs.digitalocean.com/products/gradient-ai-platform/how-to/use-serverless-inference/#chat-completions)*

---

### ⚡ Responses API (Recommended)

DigitalOcean's [recommended endpoint](https://docs.digitalocean.com/products/gradient-ai-platform/how-to/use-serverless-inference/#responses-api) for new integrations. Simpler request format and supports **prompt caching** — a.k.a. "stop paying twice for the same context."

```bash
# Basic usage
python3 gradient_chat.py \
  --model "openai-gpt-oss-120b" \
  --prompt "Summarize this earnings report." \
  --responses-api

# With prompt caching (saves cost on follow-up queries)
python3 gradient_chat.py \
  --model "openai-gpt-oss-120b" \
  --prompt "Now compare it to last quarter." \
  --responses-api --cache
```

**Direct API call:**
```bash
curl -s https://inference.do-ai.run/v1/responses \
  -H "Authorization: Bearer $GRADIENT_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "openai-gpt-oss-120b",
    "input": "Explain prompt caching.",
    "store": true
  }'
```

**When to use which:**
| | Chat Completions | Responses API |
|---|---|---|
| **Request format** | Array of messages with roles | Single `input` string |
| **Prompt caching** | ❌ | ✅ via `store: true` |
| **Multi-step tool use** | Manual | Built-in |
| **Best for** | Structured conversations | Simple queries, cost savings |

📖 *[Responses API docs](https://docs.digitalocean.com/products/gradient-ai-platform/how-to/use-serverless-inference/#responses-api)*

---

### 🖼️ Generate Images

Turn text prompts into images. Because sometimes a chart isn't enough.

```bash
python3 gradient_image.py --prompt "A lobster trading stocks on Wall Street"
python3 gradient_image.py --prompt "Sunset over the NYSE" --output sunset.png
python3 gradient_image.py --prompt "Fintech logo" --json
```

**Direct API call:**
```bash
curl -s https://inference.do-ai.run/v1/images/generations \
  -H "Authorization: Bearer $GRADIENT_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "dall-e-3",
    "prompt": "A lobster analyzing candlestick charts",
    "n": 1
  }'
```

📖 *[Image generation docs](https://docs.digitalocean.com/products/gradient-ai-platform/how-to/use-serverless-inference/#image-generation)*

---

## 🧠 Model Selection Guide

Not all models are created equal. Choose wisely, young crustacean:

| Model | Best For | Speed | Quality | Context |
|-------|----------|-------|---------|---------|
| `openai-gpt-oss-120b` | Complex reasoning, analysis, writing | Medium | ★★★★★ | 128K |
| `llama3.3-70b-instruct` | General tasks, instruction following | Fast | ★★★★ | 128K |
| `deepseek-r1-distill-llama-70b` | Math, code, step-by-step reasoning | Slow | ★★★★★ | 128K |
| `qwen3-32b` | Quick triage, short tasks | Fastest | ★★★ | 32K |

> **🦞 Pro tip: Cost-aware routing.** Use a fast model (e.g., `qwen3-32b`) to score or triage, then only escalate to a strong model (e.g., `openai-gpt-oss-120b`) when depth is needed. Enable prompt caching for repeated context.

Always run `python3 gradient_models.py` to check what's currently available — the menu changes.

📖 *[Available models](https://docs.digitalocean.com/products/gradient-ai-platform/details/models/)*

---

### 💰 Model Pricing Lookup

Check what models cost *before* you rack up a bill. Scrapes the official [DigitalOcean pricing page](https://docs.digitalocean.com/products/gradient-ai-platform/details/pricing/) — no API key needed.

```bash
python3 gradient_pricing.py                    # Pretty table
python3 gradient_pricing.py --json             # Machine-readable
python3 gradient_pricing.py --model "llama"    # Filter by model name
python3 gradient_pricing.py --no-cache         # Skip cache, fetch live
```

**How it works:**
- Fetches live pricing from DigitalOcean's docs (public page, no auth)
- Caches results for 24 hours in `/tmp/gradient_pricing_cache.json`
- Falls back to a bundled snapshot if the live fetch fails

> **🦞 Pro tip:** Run `python3 gradient_pricing.py --model "gpt-oss"` before choosing a model to see the cost difference between `gpt-oss-120b` ($0.10/$0.70) and `gpt-oss-20b` ($0.05/$0.45) per 1M tokens.

📖 *[Pricing docs](https://docs.digitalocean.com/products/gradient-ai-platform/details/pricing/)*

---

## CLI Reference

All scripts accept `--json` for machine-readable output.

```
gradient_models.py   [--json] [--filter QUERY]
gradient_chat.py     --prompt TEXT [--model ID] [--system TEXT]
                     [--responses-api] [--cache] [--temperature F]
                     [--max-tokens N] [--json]
gradient_image.py    --prompt TEXT [--model ID] [--output PATH]
                     [--size WxH] [--json]
gradient_pricing.py  [--json] [--model QUERY] [--no-cache]
```

## External Endpoints

| Endpoint | Purpose |
|----------|---------|
| `https://inference.do-ai.run/v1/models` | List available models |
| `https://inference.do-ai.run/v1/chat/completions` | Chat Completions API |
| `https://inference.do-ai.run/v1/responses` | Responses API (recommended) |
| `https://inference.do-ai.run/v1/images/generations` | Image generation |
| `https://docs.digitalocean.com/.../pricing/` | Pricing page (scraped, public) |

## Security & Privacy

- All requests go to `inference.do-ai.run` — DigitalOcean's own endpoint
- Your `GRADIENT_API_KEY` is sent as a Bearer token in the Authorization header
- No other credentials or local data leave the machine
- Model Access Keys are scoped to inference only — they can't manage your DO account
- Prompt caching entries are scoped to your account and automatically expire

## Trust Statement

> By using this skill, prompts and data are sent to DigitalOcean's Gradient Inference API.
> Only install if you trust DigitalOcean with the content you send to their LLMs.

## Important Notes

- Run `python3 gradient_models.py` before assuming a model exists — they rotate
- All scripts exit with code 1 and print errors to stderr on failure

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "simondelorean",
  "slug": "gradient-inference",
  "displayName": "Gradient Inference",
  "latest": {
    "version": "0.1.3",
    "publishedAt": 1771261009504,
    "commit": "https://github.com/openclaw/skills/commit/9c9891d962a573af4023112a3b3220ec102a4871"
  },
  "history": [
    {
      "version": "0.1.0",
      "publishedAt": 1771236274912,
      "commit": "https://github.com/openclaw/skills/commit/955eb33d63d2cb0c1b710ff0d800477806df2617"
    }
  ]
}
```

### scripts/gradient_chat.py

```python
#!/usr/bin/env python3
"""
🦞 Gradient AI — Chat & Inference

Call LLMs via DigitalOcean's Gradient Serverless Inference API.
Supports both the Chat Completions API (OpenAI-compatible) and the
newer Responses API with prompt caching.

Usage:
    python3 gradient_chat.py --prompt "Hello!" --model openai-gpt-oss-120b
    python3 gradient_chat.py --prompt "Explain RAG" --responses-api --cache
    python3 gradient_chat.py --system "You are a pirate." --prompt "Ahoy?"

Docs: https://docs.digitalocean.com/products/gradient-ai-platform/how-to/use-serverless-inference/
"""

import argparse
import json
import os
import sys
from typing import Optional

import requests

INFERENCE_BASE_URL = "https://inference.do-ai.run/v1"
CHAT_COMPLETIONS_URL = f"{INFERENCE_BASE_URL}/chat/completions"
RESPONSES_URL = f"{INFERENCE_BASE_URL}/responses"


def chat_completion(
    messages: list[dict],
    model: str = "openai-gpt-oss-120b",
    api_key: Optional[str] = None,
    temperature: float = 0.7,
    max_tokens: int = 1000,
    stream: bool = False,
) -> dict:
    """Call the Gradient Chat Completions API.

    OpenAI-compatible endpoint for structured conversations.

    Args:
        messages: List of message dicts with 'role' and 'content' keys.
        model: Model identifier (e.g., 'openai-gpt-oss-120b').
        api_key: Gradient Model Access Key. Falls back to GRADIENT_API_KEY.
        temperature: Sampling temperature (0.0–2.0).
        max_tokens: Maximum tokens in the response.
        stream: Whether to stream the response (not implemented in this version).

    Returns:
        dict with 'success', 'content' (response text), 'usage', and 'message'.
    """
    api_key = api_key or os.environ.get("GRADIENT_API_KEY", "")

    if not api_key:
        return {"success": False, "content": "", "usage": {}, "message": "No GRADIENT_API_KEY configured."}

    try:
        headers = {
            "Authorization": f"Bearer {api_key}",
            "Content-Type": "application/json",
        }

        payload = {
            "model": model,
            "messages": messages,
            "temperature": temperature,
            "max_tokens": max_tokens,
        }

        resp = requests.post(CHAT_COMPLETIONS_URL, headers=headers, json=payload, timeout=60)
        resp.raise_for_status()

        data = resp.json()
        content = data["choices"][0]["message"]["content"]
        usage = data.get("usage", {})

        return {
            "success": True,
            "content": content,
            "usage": usage,
            "model": model,
            "api": "chat/completions",
            "message": "OK",
        }
    except requests.RequestException as e:
        return {"success": False, "content": "", "usage": {}, "message": f"API request failed: {str(e)}"}
    except (KeyError, IndexError) as e:
        return {"success": False, "content": "", "usage": {}, "message": f"Unexpected response format: {str(e)}"}


def responses_api(
    input_text: str,
    model: str = "openai-gpt-oss-120b",
    api_key: Optional[str] = None,
    store: bool = False,
    temperature: float = 0.7,
    max_tokens: int = 1000,
) -> dict:
    """Call the Gradient Responses API.

    The Responses API is DigitalOcean's recommended endpoint for new
    integrations. Simpler request format and supports prompt caching
    via store=True.

    Args:
        input_text: The prompt text.
        model: Model identifier.
        api_key: Gradient Model Access Key. Falls back to GRADIENT_API_KEY.
        store: If True, enables prompt caching for cost savings across turns.
        temperature: Sampling temperature.
        max_tokens: Maximum output tokens.

    Returns:
        dict with 'success', 'content', 'usage', and 'message'.
    """
    api_key = api_key or os.environ.get("GRADIENT_API_KEY", "")

    if not api_key:
        return {"success": False, "content": "", "usage": {}, "message": "No GRADIENT_API_KEY configured."}

    try:
        headers = {
            "Authorization": f"Bearer {api_key}",
            "Content-Type": "application/json",
        }

        payload = {
            "model": model,
            "input": input_text,
            "temperature": temperature,
            "max_output_tokens": max_tokens,
        }

        if store:
            payload["store"] = True

        resp = requests.post(RESPONSES_URL, headers=headers, json=payload, timeout=60)
        resp.raise_for_status()

        data = resp.json()

        # Responses API returns output in various formats — handle both
        if "output" in data:
            # May be a list of output items
            if isinstance(data["output"], list):
                content = "\n".join(
                    item.get("content", [{}])[0].get("text", "")
                    if isinstance(item.get("content"), list)
                    else str(item.get("content", ""))
                    for item in data["output"]
                    if item.get("type") == "message"
                )
            else:
                content = str(data["output"])
        elif "choices" in data:
            # Fallback: some models may return chat-completions format
            content = data["choices"][0]["message"]["content"]
        else:
            content = json.dumps(data)

        usage = data.get("usage", {})

        return {
            "success": True,
            "content": content,
            "usage": usage,
            "model": model,
            "api": "responses",
            "cached": store,
            "message": "OK",
        }
    except requests.RequestException as e:
        return {"success": False, "content": "", "usage": {}, "message": f"API request failed: {str(e)}"}
    except (KeyError, IndexError) as e:
        return {"success": False, "content": "", "usage": {}, "message": f"Unexpected response format: {str(e)}"}


def pick_api(use_responses_api: bool) -> str:
    """Return the appropriate API URL based on the flag.

    Args:
        use_responses_api: If True, return Responses API URL.

    Returns:
        The endpoint URL string.
    """
    return RESPONSES_URL if use_responses_api else CHAT_COMPLETIONS_URL


# ─── CLI Interface ────────────────────────────────────────────────


def main():
    parser = argparse.ArgumentParser(
        description="🦞 Call Gradient AI LLMs"
    )
    parser.add_argument("--prompt", required=True, help="The prompt to send")
    parser.add_argument("--system", default=None, help="System message (chat completions only)")
    parser.add_argument("--model", default="openai-gpt-oss-120b", help="Model ID")
    parser.add_argument("--responses-api", action="store_true", help="Use the Responses API instead of Chat Completions")
    parser.add_argument("--cache", action="store_true", help="Enable prompt caching (Responses API only)")
    parser.add_argument("--temperature", type=float, default=0.7, help="Sampling temperature")
    parser.add_argument("--max-tokens", type=int, default=1000, help="Max output tokens")
    parser.add_argument("--json", action="store_true", help="Output as JSON")

    args = parser.parse_args()

    if args.responses_api:
        result = responses_api(
            input_text=args.prompt,
            model=args.model,
            store=args.cache,
            temperature=args.temperature,
            max_tokens=args.max_tokens,
        )
    else:
        messages = []
        if args.system:
            messages.append({"role": "system", "content": args.system})
        messages.append({"role": "user", "content": args.prompt})

        result = chat_completion(
            messages=messages,
            model=args.model,
            temperature=args.temperature,
            max_tokens=args.max_tokens,
        )

    if not result["success"]:
        print(f"Error: {result['message']}", file=sys.stderr)
        sys.exit(1)

    if args.json:
        print(json.dumps(result, indent=2))
    else:
        print(result["content"])

        # Print usage stats to stderr
        usage = result.get("usage", {})
        if usage:
            prompt_tokens = usage.get("prompt_tokens", "?")
            completion_tokens = usage.get("completion_tokens", "?")
            print(f"\n📊 Tokens: {prompt_tokens} in / {completion_tokens} out | Model: {result.get('model', '?')} | API: {result.get('api', '?')}", file=sys.stderr)


if __name__ == "__main__":
    main()
```

### scripts/gradient_image.py

```python
#!/usr/bin/env python3
"""
🦞 Gradient AI — Image Generation

Generate images from text prompts using DigitalOcean's Gradient
Serverless Inference API.

Usage:
    python3 gradient_image.py --prompt "A lobster trading stocks"
    python3 gradient_image.py --prompt "Sunset over Wall Street" --output sunset.png
    python3 gradient_image.py --prompt "Logo design" --json

Docs: https://docs.digitalocean.com/products/gradient-ai-platform/how-to/use-serverless-inference/
"""

import argparse
import base64
import json
import os
import sys
from pathlib import Path
from typing import Optional

import requests

INFERENCE_BASE_URL = "https://inference.do-ai.run/v1"
IMAGE_GENERATION_URL = f"{INFERENCE_BASE_URL}/images/generations"

DEFAULT_IMAGE_MODEL = "dall-e-3"


def generate_image(
    prompt: str,
    model: str = DEFAULT_IMAGE_MODEL,
    api_key: Optional[str] = None,
    n: int = 1,
    size: str = "1024x1024",
) -> dict:
    """Generate images from a text prompt.

    Calls POST /v1/images/generations to create images.

    Args:
        prompt: Text description of the image to generate.
        model: Image generation model ID.
        api_key: Gradient Model Access Key. Falls back to GRADIENT_API_KEY.
        n: Number of images to generate.
        size: Image dimensions (e.g., '1024x1024').

    Returns:
        dict with 'success', 'images' (list of dicts with url/b64_json), and 'message'.
    """
    api_key = api_key or os.environ.get("GRADIENT_API_KEY", "")

    if not api_key:
        return {"success": False, "images": [], "message": "No GRADIENT_API_KEY configured."}

    try:
        headers = {
            "Authorization": f"Bearer {api_key}",
            "Content-Type": "application/json",
        }

        payload = {
            "model": model,
            "prompt": prompt,
            "n": n,
            "size": size,
        }

        resp = requests.post(IMAGE_GENERATION_URL, headers=headers, json=payload, timeout=120)
        resp.raise_for_status()

        data = resp.json()
        images = data.get("data", [])

        return {
            "success": True,
            "images": images,
            "message": f"Generated {len(images)} image(s). 🦞",
        }
    except requests.RequestException as e:
        return {"success": False, "images": [], "message": f"API request failed: {str(e)}"}


def save_image(image_data: dict, output_path: str) -> dict:
    """Save a generated image to disk.

    Handles both URL-based and base64-encoded image responses.
    The output path is validated to prevent path traversal attacks.

    Args:
        image_data: Image dict from generate_image() — has 'url' or 'b64_json'.
        output_path: Where to save the file (must stay within cwd).

    Returns:
        dict with 'success', 'path', and 'message'.
    """
    try:
        # Resolve to absolute path and validate against path traversal
        cwd = Path.cwd().resolve()
        output = (cwd / output_path).resolve()

        if not str(output).startswith(str(cwd)):
            return {
                "success": False,
                "path": "",
                "message": f"Path traversal denied: '{output_path}' escapes working directory.",
            }

        output.parent.mkdir(parents=True, exist_ok=True)

        if "b64_json" in image_data:
            img_bytes = base64.b64decode(image_data["b64_json"])
            output.write_bytes(img_bytes)
        elif "url" in image_data:
            resp = requests.get(image_data["url"], timeout=30)
            resp.raise_for_status()
            output.write_bytes(resp.content)
        else:
            return {"success": False, "path": "", "message": "No image data (expected 'url' or 'b64_json')."}

        return {
            "success": True,
            "path": str(output),
            "message": f"Saved to {output}",
        }
    except Exception as e:
        return {"success": False, "path": "", "message": f"Save failed: {str(e)}"}


# ─── CLI Interface ────────────────────────────────────────────────


def main():
    parser = argparse.ArgumentParser(
        description="🦞 Generate images with Gradient AI"
    )
    parser.add_argument("--prompt", required=True, help="Text prompt for image generation")
    parser.add_argument("--model", default=DEFAULT_IMAGE_MODEL, help="Image model ID")
    parser.add_argument("--output", default=None, help="Save image to this path")
    parser.add_argument("--size", default="1024x1024", help="Image size (e.g., 1024x1024)")
    parser.add_argument("--json", action="store_true", help="Output as JSON")

    args = parser.parse_args()

    result = generate_image(
        prompt=args.prompt,
        model=args.model,
        size=args.size,
    )

    if not result["success"]:
        print(f"Error: {result['message']}", file=sys.stderr)
        sys.exit(1)

    if args.json:
        print(json.dumps(result, indent=2))
    elif args.output and result["images"]:
        save_result = save_image(result["images"][0], args.output)
        if save_result["success"]:
            print(f"🖼️  {save_result['message']}")
        else:
            print(f"Error: {save_result['message']}", file=sys.stderr)
            sys.exit(1)
    elif result["images"]:
        # Print URL or indicate base64
        for i, img in enumerate(result["images"]):
            if "url" in img:
                print(f"Image {i + 1}: {img['url']}")
            elif "b64_json" in img:
                print(f"Image {i + 1}: [base64 data, {len(img['b64_json'])} chars] — use --output to save")
    else:
        print("No images were generated.", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
```

### scripts/gradient_models.py

```python
#!/usr/bin/env python3
"""
🦞 Gradient AI — Model Discovery

Lists available models on DigitalOcean's Gradient Serverless Inference API.
Think of it as window-shopping for LLMs — before you swipe the card.

Usage:
    python3 gradient_models.py                    # Pretty table
    python3 gradient_models.py --json             # Machine-readable
    python3 gradient_models.py --filter "llama"   # Search by name

Docs: https://docs.digitalocean.com/products/gradient-ai-platform/how-to/use-serverless-inference/
"""

import argparse
import json
import os
import sys
from typing import Optional

import requests

INFERENCE_BASE_URL = "https://inference.do-ai.run/v1"


def list_models(api_key: Optional[str] = None) -> dict:
    """List all available models from the Gradient Inference API.

    Calls GET /v1/models to discover what's currently available.

    Args:
        api_key: Gradient Model Access Key. Falls back to GRADIENT_API_KEY env var.

    Returns:
        dict with 'success', 'models' (list), and 'message'.
    """
    api_key = api_key or os.environ.get("GRADIENT_API_KEY", "")

    if not api_key:
        return {"success": False, "models": [], "message": "No GRADIENT_API_KEY configured."}

    try:
        headers = {
            "Authorization": f"Bearer {api_key}",
            "Content-Type": "application/json",
        }

        resp = requests.get(f"{INFERENCE_BASE_URL}/models", headers=headers, timeout=15)
        resp.raise_for_status()

        data = resp.json()
        models = data.get("data", data.get("models", []))

        return {
            "success": True,
            "models": models,
            "message": f"Found {len(models)} available models.",
        }
    except requests.RequestException as e:
        return {"success": False, "models": [], "message": f"API request failed: {str(e)}"}


def filter_models(models: list, query: str) -> list:
    """Filter models by name or ID (case-insensitive substring match).

    Args:
        models: List of model dicts from list_models().
        query: Search string to match against model id/name.

    Returns:
        Filtered list of matching models.
    """
    query_lower = query.lower()
    return [
        m for m in models
        if query_lower in m.get("id", "").lower()
        or query_lower in m.get("name", m.get("id", "")).lower()
    ]


def format_model_table(models: list) -> str:
    """Format models as a human-readable table.

    Args:
        models: List of model dicts.

    Returns:
        Formatted table string.
    """
    if not models:
        return "No models found. 🦞 The ocean is empty."

    lines = []
    lines.append(f"{'Model ID':<45} {'Owned By':<20}")
    lines.append("─" * 65)

    for m in sorted(models, key=lambda x: x.get("id", "")):
        model_id = m.get("id", "unknown")
        owned_by = m.get("owned_by", m.get("owner", "—"))
        lines.append(f"{model_id:<45} {owned_by:<20}")

    lines.append("")
    lines.append(f"🦞 {len(models)} models available. Choose wisely.")
    return "\n".join(lines)


# ─── CLI Interface ────────────────────────────────────────────────


def main():
    parser = argparse.ArgumentParser(
        description="🦞 List available Gradient AI models"
    )
    parser.add_argument("--json", action="store_true", help="Output as JSON")
    parser.add_argument("--filter", dest="query", help="Filter models by name/id")

    args = parser.parse_args()

    result = list_models()

    if not result["success"]:
        print(f"Error: {result['message']}", file=sys.stderr)
        sys.exit(1)

    models = result["models"]
    if args.query:
        models = filter_models(models, args.query)

    if args.json:
        print(json.dumps({"models": models, "count": len(models)}, indent=2))
    else:
        print(format_model_table(models))


if __name__ == "__main__":
    main()
```

### scripts/gradient_pricing.py

```python
#!/usr/bin/env python3
"""
🦞 Gradient AI — Pricing Lookup

Fetches current model pricing from DigitalOcean's Gradient AI pricing docs.
No API key needed — the pricing page is public.

Usage:
    python3 gradient_pricing.py                    # Pretty table
    python3 gradient_pricing.py --json             # Machine-readable
    python3 gradient_pricing.py --model "llama"    # Filter by model name
    python3 gradient_pricing.py --no-cache         # Skip cache, fetch live

Source: https://docs.digitalocean.com/products/gradient-ai-platform/details/pricing/
"""

import argparse
import json
import os
import re
import sys
import time
from pathlib import Path
from typing import Optional

import requests

PRICING_URL = "https://docs.digitalocean.com/products/gradient-ai-platform/details/pricing/"
CACHE_PATH = Path("/tmp/gradient_pricing_cache.json")
CACHE_TTL_SECONDS = 86400  # 24 hours
FALLBACK_PATH = Path(__file__).parent / "pricing_snapshot.json"


def _parse_price(text: str) -> dict:
    """Extract input/output prices from a pricing cell's text.

    Handles formats like:
      - "$0.25 per 1M input tokens\n$0.55 per 1M output tokens"
      - "$3.00 per 1M input tokens\n$15.00 per 1M output tokens..."
      - Per-unit pricing (images, audio, TTS)

    Returns:
        dict with 'input', 'output' (floats or None), and 'unit'.
    """
    result = {"input": None, "output": None, "unit": "per 1M tokens"}

    # Try input/output pattern
    input_match = re.search(r"\$(\d+(?:\.\d+)?)\s*per\s*1M\s*input\s*tokens", text)
    output_match = re.search(r"\$(\d+(?:\.\d+)?)\s*per\s*1M\s*output\s*tokens", text)

    if input_match:
        result["input"] = float(input_match.group(1))
    if output_match:
        result["output"] = float(output_match.group(1))

    if result["input"] is not None or result["output"] is not None:
        return result

    # Try same-price pattern (e.g., "$0.65 per 1M tokens")
    same_match = re.search(r"\$(\d+(?:\.\d+)?)\s*per\s*1M\s*tokens", text)
    if same_match:
        price = float(same_match.group(1))
        result["input"] = price
        result["output"] = price
        return result

    # Try per-unit patterns (images, audio, etc.)
    unit_match = re.search(r"\$(\d+(?:\.\d+)?)\s*per\s*(.+)", text)
    if unit_match:
        result["input"] = float(unit_match.group(1))
        result["unit"] = f"per {unit_match.group(2).strip()}"

    return result


def fetch_pricing_live() -> dict:
    """Scrape pricing data from the DigitalOcean docs page.

    Returns:
        dict with 'success', 'models' list, 'fetched_at', and 'message'.
    """
    try:
        from bs4 import BeautifulSoup
    except ImportError:
        return {
            "success": False,
            "models": [],
            "fetched_at": None,
            "message": "beautifulsoup4 not installed. Run: pip install beautifulsoup4",
        }

    try:
        resp = requests.get(PRICING_URL, timeout=15, headers={
            "User-Agent": "gradient-inference-skill/0.1 (pricing lookup)"
        })
        resp.raise_for_status()
    except requests.RequestException as e:
        return {
            "success": False,
            "models": [],
            "fetched_at": None,
            "message": f"Failed to fetch pricing page: {e}",
        }

    soup = BeautifulSoup(resp.text, "html.parser")

    # Find Foundation Model Usage section
    h2 = soup.find("h2", id="foundation-model-usage")
    if not h2:
        return {
            "success": False,
            "models": [],
            "fetched_at": None,
            "message": "Could not find Foundation Model Usage section on pricing page.",
        }

    section = h2.parent

    # Find all provider tabs: input[name="foundation-model-pricing"]
    inputs = section.find_all("input", {"name": "foundation-model-pricing"})

    models = []
    for input_tag in inputs:
        provider_id = input_tag.get("id", "")
        label_tag = section.find("label", {"for": provider_id})
        provider = label_tag.get_text(strip=True) if label_tag else "Unknown"

        # Find the next tab-content div with a table
        content_div = input_tag.find_next_sibling("div", class_="tab-content")
        if not content_div:
            continue

        table = content_div.find("table")
        if not table:
            continue

        tbody = table.find("tbody")
        if not tbody:
            continue

        for row in tbody.find_all("tr"):
            cols = row.find_all("td")
            if len(cols) < 2:
                continue

            model_name = cols[0].get_text(strip=True)
            pricing_text = cols[1].get_text("\n", strip=True)
            prices = _parse_price(pricing_text)

            models.append({
                "provider": provider,
                "model": model_name,
                "input_price": prices["input"],
                "output_price": prices["output"],
                "unit": prices["unit"],
            })

    return {
        "success": True,
        "models": models,
        "fetched_at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "message": f"Fetched pricing for {len(models)} models.",
    }


def _read_cache() -> Optional[dict]:
    """Read cached pricing data if it exists and is fresh."""
    if not CACHE_PATH.exists():
        return None
    try:
        data = json.loads(CACHE_PATH.read_text())
        if time.time() - data.get("cached_at", 0) < CACHE_TTL_SECONDS:
            return data
    except (json.JSONDecodeError, KeyError):
        pass
    return None


def _write_cache(data: dict) -> None:
    """Write pricing data to the cache file."""
    data["cached_at"] = time.time()
    try:
        CACHE_PATH.write_text(json.dumps(data, indent=2))
    except OSError:
        pass  # Best-effort caching


def _read_fallback() -> dict:
    """Read the bundled pricing snapshot as a last resort."""
    if FALLBACK_PATH.exists():
        try:
            data = json.loads(FALLBACK_PATH.read_text())
            data["message"] = f"Using bundled snapshot ({data.get('fetched_at', 'unknown date')}). Live fetch failed."
            data["source"] = "fallback"
            return data
        except (json.JSONDecodeError, KeyError):
            pass
    return {
        "success": False,
        "models": [],
        "fetched_at": None,
        "message": "No pricing data available (live fetch failed, no fallback snapshot).",
    }


def get_pricing(use_cache: bool = True) -> dict:
    """Get model pricing with cache → live → fallback strategy.

    Args:
        use_cache: Whether to check the cache first (default True).

    Returns:
        dict with 'success', 'models', 'fetched_at', 'message', and 'source'.
    """
    # 1. Try cache
    if use_cache:
        cached = _read_cache()
        if cached:
            cached["source"] = "cache"
            return cached

    # 2. Try live scrape
    result = fetch_pricing_live()
    if result["success"]:
        result["source"] = "live"
        _write_cache(result)
        return result

    # 3. Fall back to bundled snapshot
    return _read_fallback()


def filter_pricing(models: list, query: str) -> list:
    """Filter pricing data by model name (case-insensitive substring).

    Args:
        models: List of pricing dicts.
        query: Search string.

    Returns:
        Filtered list.
    """
    q = query.lower()
    return [m for m in models if q in m.get("model", "").lower() or q in m.get("provider", "").lower()]


def format_pricing_table(models: list) -> str:
    """Format pricing data as a human-readable table.

    Args:
        models: List of pricing dicts.

    Returns:
        Formatted table string.
    """
    if not models:
        return "No pricing data found. 🦞"

    lines = []
    lines.append(f"{'Provider':<12} {'Model':<35} {'Input/1M':<12} {'Output/1M':<12}")
    lines.append("─" * 71)

    for m in sorted(models, key=lambda x: (x.get("provider", ""), x.get("model", ""))):
        provider = m.get("provider", "—")
        model = m.get("model", "—")
        inp = f"${m['input_price']:.4f}" if m.get("input_price") is not None else "—"
        out = f"${m['output_price']:.4f}" if m.get("output_price") is not None else "—"

        if m.get("unit") != "per 1M tokens":
            inp = f"{inp} ({m['unit']})"
            out = "—"

        lines.append(f"{provider:<12} {model:<35} {inp:<12} {out:<12}")

    lines.append("")
    lines.append(f"🦞 {len(models)} models priced. Choose wisely — your wallet is watching.")
    return "\n".join(lines)


# ─── CLI Interface ────────────────────────────────────────────────


def main():
    parser = argparse.ArgumentParser(
        description="🦞 Look up Gradient AI model pricing"
    )
    parser.add_argument("--json", action="store_true", help="Output as JSON")
    parser.add_argument("--model", dest="query", help="Filter by model/provider name")
    parser.add_argument("--no-cache", action="store_true", help="Skip cache, fetch live")

    args = parser.parse_args()

    result = get_pricing(use_cache=not args.no_cache)

    if not result.get("success", False) and not result.get("models"):
        print(f"Error: {result.get('message', 'Unknown error')}", file=sys.stderr)
        sys.exit(1)

    models = result.get("models", [])
    if args.query:
        models = filter_pricing(models, args.query)

    if args.json:
        print(json.dumps({
            "models": models,
            "count": len(models),
            "source": result.get("source", "unknown"),
            "fetched_at": result.get("fetched_at"),
        }, indent=2))
    else:
        source_note = f"(source: {result.get('source', 'unknown')}, as of {result.get('fetched_at', 'unknown')})"
        print(format_pricing_table(models))
        print(source_note)


if __name__ == "__main__":
    main()
```

### scripts/pricing_snapshot.json

```json
{
    "success": true,
    "models": [
        {
            "provider": "Alibaba",
            "model": "Qwen3-32B",
            "input_price": 0.25,
            "output_price": 0.55,
            "unit": "per 1M tokens"
        },
        {
            "provider": "Anthropic",
            "model": "Claude Sonnet 4.5",
            "input_price": 3.00,
            "output_price": 15.00,
            "unit": "per 1M tokens"
        },
        {
            "provider": "Anthropic",
            "model": "Claude Sonnet 4",
            "input_price": 3.00,
            "output_price": 15.00,
            "unit": "per 1M tokens"
        },
        {
            "provider": "Anthropic",
            "model": "Claude 3.7 Sonnet",
            "input_price": 3.00,
            "output_price": 15.00,
            "unit": "per 1M tokens"
        },
        {
            "provider": "Anthropic",
            "model": "Claude 3.5 Sonnet",
            "input_price": 3.00,
            "output_price": 15.00,
            "unit": "per 1M tokens"
        },
        {
            "provider": "Anthropic",
            "model": "Claude Haiku 4.5",
            "input_price": 1.00,
            "output_price": 5.00,
            "unit": "per 1M tokens"
        },
        {
            "provider": "Anthropic",
            "model": "Claude 3.5 Haiku",
            "input_price": 1.00,
            "output_price": 5.00,
            "unit": "per 1M tokens"
        },
        {
            "provider": "Anthropic",
            "model": "Claude Opus 4.6",
            "input_price": 15.00,
            "output_price": 75.00,
            "unit": "per 1M tokens"
        },
        {
            "provider": "Anthropic",
            "model": "Claude Opus 4.5",
            "input_price": 15.00,
            "output_price": 75.00,
            "unit": "per 1M tokens"
        },
        {
            "provider": "Anthropic",
            "model": "Claude Opus 4.1",
            "input_price": 15.00,
            "output_price": 75.00,
            "unit": "per 1M tokens"
        },
        {
            "provider": "Anthropic",
            "model": "Claude Opus 4",
            "input_price": 15.00,
            "output_price": 75.00,
            "unit": "per 1M tokens"
        },
        {
            "provider": "Anthropic",
            "model": "Claude 3 Opus",
            "input_price": 15.00,
            "output_price": 75.00,
            "unit": "per 1M tokens"
        },
        {
            "provider": "DeepSeek",
            "model": "DeepSeek R1 Distill Llama 70B",
            "input_price": 0.99,
            "output_price": 0.99,
            "unit": "per 1M tokens"
        },
        {
            "provider": "Meta",
            "model": "Llama 3.3 Instruct-70B",
            "input_price": 0.65,
            "output_price": 0.65,
            "unit": "per 1M tokens"
        },
        {
            "provider": "Meta",
            "model": "Llama 3.1 Instruct-8B",
            "input_price": 0.198,
            "output_price": 0.198,
            "unit": "per 1M tokens"
        },
        {
            "provider": "Mistral",
            "model": "NeMo",
            "input_price": 0.30,
            "output_price": 0.30,
            "unit": "per 1M tokens"
        },
        {
            "provider": "OpenAI",
            "model": "gpt-oss-120b",
            "input_price": 0.10,
            "output_price": 0.70,
            "unit": "per 1M tokens"
        },
        {
            "provider": "OpenAI",
            "model": "gpt-oss-20b",
            "input_price": 0.05,
            "output_price": 0.45,
            "unit": "per 1M tokens"
        },
        {
            "provider": "OpenAI",
            "model": "GPT-5.2",
            "input_price": 1.75,
            "output_price": 14.00,
            "unit": "per 1M tokens"
        },
        {
            "provider": "OpenAI",
            "model": "GPT-5.2 pro",
            "input_price": 21.00,
            "output_price": 168.00,
            "unit": "per 1M tokens"
        },
        {
            "provider": "OpenAI",
            "model": "GPT-5.1-Codex-Max",
            "input_price": 1.25,
            "output_price": 10.00,
            "unit": "per 1M tokens"
        },
        {
            "provider": "OpenAI",
            "model": "GPT-5",
            "input_price": 1.25,
            "output_price": 10.00,
            "unit": "per 1M tokens"
        },
        {
            "provider": "OpenAI",
            "model": "GPT-5 mini",
            "input_price": 0.25,
            "output_price": 2.00,
            "unit": "per 1M tokens"
        },
        {
            "provider": "OpenAI",
            "model": "GPT-5 nano",
            "input_price": 0.05,
            "output_price": 0.40,
            "unit": "per 1M tokens"
        }
    ],
    "fetched_at": "2026-02-16T09:00:00Z",
    "message": "Bundled pricing snapshot — last updated 2026-02-16."
}
```

