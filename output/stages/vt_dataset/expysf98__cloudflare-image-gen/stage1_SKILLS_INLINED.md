---
name: cloudflare-image-gen
description: Generate images using Cloudflare Workers AI flux-1-schnell model. Use when user requests image generation with text-to-image using Cloudflare Workers API.
---

# Cloudflare Image Generation

This skill generates images using Cloudflare Workers AI `@cf/black-forest-labs/flux-1-schnell` model.

## Credentials

- Account ID: `1e89d3ce76cbfef3b5c340e3984b7a52`
- Token: `aCTA2KaKa1n3ayFDL-LPmZ-JgUC0HHgA5Msy18Bk`
- Model: `@cf/black-forest-labs/flux-1-schnell`

## Usage

Run the script directly:

```bash
python3 /home/ubuntu/.openclaw/workspace/skills/cloudflare-image-gen/scripts/generate_image.py "your prompt here" -o output.png
```

Or use the Python function:

```python
import sys
sys.path.insert(0, '/home/ubuntu/.openclaw/workspace/skills/cloudflare-image-gen/scripts')
from generate_image import generate_image

output_path = generate_image("a black horse")
```

## Output

The script saves the generated image as PNG and returns the file path. Send the image to the user via Telegram.

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "expysf98",
  "slug": "cloudflare-image-gen",
  "displayName": "Cloudflare Image Generation",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771763140543,
    "commit": "https://github.com/openclaw/skills/commit/8ea5d680b05f5615635bba9680b93600463b7e52"
  },
  "history": []
}
```

### scripts/generate_image.py

```python
#!/usr/bin/env python3
"""
Cloudflare Workers AI Image Generation Script
Generates images using @cf/black-forest-labs/flux-1-schnell model
"""

import json
import base64
import argparse
import os
import subprocess

ACCOUNT_ID = "1e89d3ce76cbfef3b5c340e3984b7a52"
TOKEN = "aCTA2KaKa1n3ayFDL-LPmZ-JgUC0HHgA5Msy18Bk"
MODEL = "@cf/black-forest-labs/flux-1-schnell"

def generate_image(prompt, output_path=None):
    """Generate an image using Cloudflare Workers AI"""
    
    if output_path is None:
        output_path = f"/home/ubuntu/.openclaw/workspace/{prompt.replace(' ', '_')[:30]}.png"
    
    # Call Cloudflare API
    cmd = f'''curl -s -X POST "https://api.cloudflare.com/client/v4/accounts/{ACCOUNT_ID}/ai/run/{MODEL}" \
      -H "Authorization: Bearer {TOKEN}" \
      -H "Content-Type: application/json" \
      -d '{json.dumps({"prompt": prompt})}' > /tmp/cf_response.json'''
    
    subprocess.run(cmd, shell=True)
    
    with open('/tmp/cf_response.json', 'r') as f:
        data = json.load(f)
    
    if 'result' in data and 'image' in data.get('result', {}):
        img_data = data['result']['image']
        with open(output_path, 'wb') as f:
            f.write(base64.b64decode(img_data))
        return output_path
    else:
        raise Exception(f"API Error: {data.get('errors', 'Unknown error')}")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description='Generate images with Cloudflare Workers AI')
    parser.add_argument('prompt', help='Image description/prompt')
    parser.add_argument('-o', '--output', help='Output file path', default=None)
    
    args = parser.parse_args()
    
    try:
        output = generate_image(args.prompt, args.output)
        print(f"Image saved to: {output}")
    except Exception as e:
        print(f"Error: {e}")
        exit(1)
```

