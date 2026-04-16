---
name: nvidia-kimi-vision
description: Analyze images using NVIDIA Kimi K2.5 vision model via NVIDIA NIM API. Perfect for adding vision to non-vision models like MiniMax M2.5, GLM-5, or any model without native image support. Supports png, jpg, jpeg, webp.
metadata:
  {
    "openclaw":
      {
        "requires": { "bins": ["python3"] },
        "install":
          [
            {
              "id": "python",
              "kind": "system",
              "label": "Install Python dependencies (requests)",
            },
          ],
      },
  }
---

# NVIDIA Kimi Vision

Fast image analysis using Kimi K2.5 multimodal model from NVIDIA NIM.

## Why This Skill?

- **Fast** - NVIDIA NIM inference 
- **Quality** - Kimi K2.5 is a solid vision model
- **Simple** - Just pass an image and prompt
- **Free tier** - Available through NVIDIA build.nvidia.com

## API Setup (IMPORTANT)

When using this skill, if no API key is found, it will automatically guide the user through setup:

### Step 1: Get a Free API Key
1. Go to **https://build.nvidia.com**
2. Sign up / Log in with GitHub or Google
3. Search for "Kimi K2.5" 
4. Click on the model and get your free API key

### Step 2: Save the Key
```bash
# Option A: Save to file (recommended)
mkdir -p ~/.config
echo 'your-api-key-here' > ~/.config/nvidia-kimi-api-key

# Option B: Pass directly when running
python3 scripts/analyze_image.py photo.jpg "What's this?" sk-your-key-here
```

### First Time Setup (for agents)
When a user tries to use this skill without an API key, the script will output clear setup instructions. Guide them through:
1. Visiting https://build.nvidia.com
2. Getting their free API key
3. Saving it to ~/.config/nvidia-kimi-api-key

## Usage

```bash
python3 scripts/analyze_image.py <image_path> "<prompt>" [api_key]
```

### Examples

```bash
# What's in this image?
python3 scripts/analyze_image.py "/path/to/image.jpg" "Describe what's in this image"

# Extract text from screenshot
python3 scripts/analyze_image.py "/path/screenshot.png" "Extract all text"

# Analyze a meme
python3 scripts/analyze_image.py "/path/meme.jpg" "Explain this meme"

# With API key inline
python3 scripts/analyze_image.py photo.jpg "What's this?" sk-xxxxx
```

## Image Formats

Supports: png, jpg, jpeg, webp

## Rate Limits

The free tier through NVIDIA NIM has some limits, but they're not clearly documented on the site. Check https://build.nvidia.com for the latest info on your specific key's limits.

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "miladnoo",
  "slug": "nvidia-kimi-vision",
  "displayName": "NVIDIA Kimi Vision",
  "latest": {
    "version": "1.0.3",
    "publishedAt": 1771381505989,
    "commit": "https://github.com/openclaw/skills/commit/949a4071d97d325305bc2ae54c7411fd2101d3ed"
  },
  "history": []
}
```

### scripts/analyze_image.py

```python
#!/usr/bin/env python3
"""Fast image analysis using NVIDIA Kimi K2.5."""

import sys
import os
import base64
import json
import requests

INVOKE_URL = "https://integrate.api.nvidia.com/v1/chat/completions"
MODEL = "moonshotai/kimi-k2.5"

def get_api_key(key_or_path=None):
    if not key_or_path:
        path = os.path.expanduser("~/.config/nvidia-kimi-api-key")
        if os.path.exists(path):
            with open(path) as f:
                return f.read().strip()
        return None
    if os.path.exists(key_or_path):
        with open(key_or_path) as f:
            return f.read().strip()
    return key_or_path

def setup_instructions():
    print("=" * 50)
    print("NVIDIA KIMI VISION - SETUP REQUIRED")
    print("=" * 50)
    print("\n1. Go to https://build.nvidia.com")
    print("2. Sign up / Log in")
    print("3. Search for 'Kimi K2.5'")
    print("4. Get your free API key")
    print("\nTo save your key permanently:")
    print("  echo 'your-api-key-here' > ~/.config/nvidia-kimi-api-key")
    print("\nOr pass it directly as the 3rd argument:")
    print("  python3 scripts/analyze_image.py <image> <prompt> <api_key>")
    print("=" * 50)

def main():
    if len(sys.argv) < 3:
        print("Usage: python3 scripts/analyze_image.py <image_path> <prompt> [api_key]")
        print("\nExample:")
        print("  python3 scripts/analyze_image.py photo.jpg 'What is this?'")
        print("  python3 scripts/analyze_image.py photo.jpg 'What is this?' sk-your-key")
        sys.exit(1)
    
    image_path = sys.argv[1]
    prompt = sys.argv[2]
    api_key = get_api_key() if len(sys.argv) < 4 else sys.argv[3]
    
    if not api_key:
        print("Error: No API key found\n")
        setup_instructions()
        sys.exit(1)
    
    if not os.path.exists(image_path):
        print(f"Error: File not found: {image_path}")
        sys.exit(1)
    
    # Read and encode
    with open(image_path, "rb") as f:
        b64 = base64.b64encode(f.read()).decode("utf-8")
    
    ext = os.path.splitext(image_path)[1].lower()
    mime = {"jpg": "image/jpeg", "jpeg": "image/jpeg", "png": "image/png", "webp": "image/webp"}.get(ext, "image/jpeg")
    
    payload = {
        "model": MODEL,
        "messages": [{"role": "user", "content": [
            {"type": "text", "text": prompt},
            {"type": "image_url", "image_url": {"url": f"data:{mime};base64,{b64}"}}
        ]}],
        "max_tokens": 2048
    }
    
    print("Sending to Kimi...", flush=True)
    
    try:
        r = requests.post(
            INVOKE_URL,
            headers={"Authorization": f"Bearer {api_key}", "Content-Type": "application/json"},
            json=payload,
            timeout=300  # 5 min max
        )
    except requests.exceptions.Timeout:
        print("Timeout - API took too long")
        sys.exit(1)
    except Exception as e:
        print(f"Error: {e}")
        sys.exit(1)
    
    if r.status_code != 200:
        print(f"API error {r.status_code}: {r.text[:300]}")
        sys.exit(1)
    
    result = r.json()
    msg = result.get("choices", [{}])[0].get("message", {})
    
    reasoning = msg.get("reasoning", "")
    content = msg.get("content", "")
    
    if reasoning:
        print(f"[Thinking] {reasoning[:200]}...", flush=True)
    print(content, flush=True)

if __name__ == "__main__":
    main()
```

