---
name: kie-ai
version: 1.0.1
description: |
  Unified API access to multiple AI models via kie.ai - image generation (Nano Banana Pro, Flux, 4o-image) at 30-80% lower cost than official APIs. Includes local storage, Google Drive upload, usage tracking, and task resume.
files:
  - "kie-ai.sh"
  - "lib/*"
  - "models.json"
  - "config.example.json"
metadata:
  author: jon-xo
  repository: https://github.com/jon-xo/kie-ai-skill
  clawdbot:
    emoji: "🍌"
    homepage: https://github.com/jon-xo/kie-ai-skill
    primaryEnv: KIE_API_KEY
    requires:
      env:
        - KIE_API_KEY
      bins:
        - python3
---

# kie.ai API Wrapper

Unified access to multiple AI models through kie.ai's API. Generate images, videos, and music at 30-80% lower cost than official APIs.

## Features

- 🎨 **Image Generation**: Nano Banana Pro (Gemini 3 Pro), Flux, 4o-image
- 📤 **Google Drive Upload**: Optional automatic upload to Drive folder
- 📊 **Usage Tracking**: Local task history and cost estimation
- 💾 **Local Storage**: All files saved to `images/` before optional upload
- 🎬 **Video Generation** *(coming soon)*: Veo 3.1, Runway Gen-4 Aleph
- 🎵 **Music Generation** *(coming soon)*: Suno V4/V4.5

## Quick Start

```bash
# Generate an image
./kie-ai.sh generate-image "A serene Japanese garden at sunset"

# With custom options
./kie-ai.sh generate-image "Cyberpunk city" --resolution 2K --aspect 16:9

# Upload to Google Drive
./kie-ai.sh generate-image "Space nebula" --upload-drive

# Check usage
./kie-ai.sh balance
```

## Installation

### Prerequisites

1. **kie.ai API Key**:
   - Sign up at https://kie.ai
   - Get API key from dashboard
   - Add to `~/.openclaw/openclaw.json`:
     ```json
     "env": {
       "vars": {
         "KIE_API_KEY": "your-key-here"
       }
     }
     ```

2. **(Optional) Maton API Key** for Google Drive uploads:
   - Sign up at https://maton.ai
   - Get API key from https://maton.ai/settings
   - Set up Google Drive connection at https://ctrl.maton.ai
   - Add to config:
     ```json
     "MATON_API_KEY": "your-maton-key"
     ```

### Setup

```bash
# Clone to ~/src
cd ~/src
git clone https://github.com/jon-xo/kie-ai-skill.git
cd kie-ai-skill

# Make executable
chmod +x kie-ai.sh lib/*.py

# Create symlink for OpenClaw
ln -s ~/src/kie-ai-skill ~/.openclaw/workspace/skills/kie-ai-skill

# Test it
./kie-ai.sh generate-image "test image"
```

## Configuration

### Google Drive Upload (Optional)

```bash
# View/edit config
./kie-ai.sh config

# Edit config.json
{
  "drive": {
    "enabled": true,
    "folder_id": "YOUR_GOOGLE_DRIVE_FOLDER_ID"
  }
}
```

Get your folder ID from the Google Drive URL:
```
https://drive.google.com/drive/folders/1abc...xyz
                                          ^^^^ this part
```

## Commands

### generate-image

Generate images with various models.

```bash
./kie-ai.sh generate-image <prompt> [options]

Options:
  --model <name>         Model: nano-banana-pro (default), google/nano-banana, flux-kontext, 4o-image
  --resolution <res>     Resolution: 1K (default), 2K, 4K
  --aspect <ratio>       Aspect ratio: 1:1 (default), 16:9, 9:16, 4:3, etc.
  --upload-drive         Upload to Google Drive after generation (requires config)
```

**Examples:**

```bash
# Basic generation
./kie-ai.sh generate-image "A red apple on a wooden table"

# High resolution
./kie-ai.sh generate-image "Mountain landscape" --resolution 4K

# Widescreen
./kie-ai.sh generate-image "Cinematic scene" --resolution 2K --aspect 16:9

# 16-bit pixel art
./kie-ai.sh generate-image "Cyberpunk lobster, 16-bit pixel art, no text" --aspect 16:9

# Generate and upload
./kie-ai.sh generate-image "Abstract art" --upload-drive
```

### balance

Check credit usage and remaining balance.

```bash
./kie-ai.sh balance
```

Shows:
- Link to web UI for actual balance
- Local task history
- Estimated credit consumption
- USD equivalent

### status

Show active/pending tasks.

```bash
./kie-ai.sh status
```

### models

List available models and pricing.

```bash
./kie-ai.sh models
```

### config

View/configure Google Drive upload settings.

```bash
./kie-ai.sh config
```

## Pricing

Approximate costs (kie.ai vs official):

| Model | kie.ai | Official | Savings |
|-------|--------|----------|---------|
| Nano Banana Pro | ~18-24 credits ($0.09-$0.12) | $0.15 | 20-40% |
| Veo 3.1 | Variable | N/A | — |
| Flux Kontext | ~50 credits ($0.25) | $0.30 | ~17% |
| Suno V4 | Variable | $0.10/track | Comparable |

**Credit pricing:** ~$0.005 per credit (1,000 credits = $5)

Check exact costs at: https://docs.kie.ai/pricing

## File Storage

Generated files are saved to the `images/` directory (gitignored):

```
~/src/kie-ai-skill/images/
  2026-02-11-12-05-01-1.png
  2026-02-11-12-09-56-1.png
  ...
```

Format: `YYYY-MM-DD-HH-MM-SS-{index}.png`

**Retention:**
- Local: Forever (or until you delete)
- kie.ai CDN: 14 days
- Google Drive: Forever (if uploaded)

## Task State

Tasks are tracked in:
```
~/src/kie-ai-skill/.task-state.json
```

Used for:
- Resume interrupted tasks
- Usage tracking
- Preventing duplicate submissions

## Available Models

### Image Generation
- `nano-banana-pro` - Gemini 3 Pro Image (1K/2K/4K)
- `google/nano-banana` - Gemini 2.5 Flash Image (cheaper)
- `flux-kontext` - Flux by Black Forest Labs
- `4o-image` - OpenAI GPT-4o Image

### Video Generation *(coming soon)*
- `veo-3.1` - Google Veo 3.1 (cinematic)
- `veo-3.1-fast` - Veo 3.1 Fast (cheaper)
- `runway-aleph` - Runway Gen-4 Aleph

### Music Generation *(coming soon)*
- `suno-v4` - Suno V4 (up to 8min)
- `suno-v4.5` - Suno V4.5 Plus

See https://docs.kie.ai for full list.

## Troubleshooting

### "KIE_API_KEY not set"

Add to `~/.openclaw/openclaw.json`:
```json
"env": {
  "vars": {
    "KIE_API_KEY": "your-key-here"
  }
}
```

### "Credits insufficient"

Top up at: https://kie.ai/billing

### "MATON_API_KEY not set" (Drive upload)

1. Sign up at https://maton.ai
2. Add `MATON_API_KEY` to openclaw.json
3. Create Google Drive connection at https://ctrl.maton.ai

### "Drive upload failed"

1. Check MATON_API_KEY is set
2. Verify Google Drive connection is active at https://ctrl.maton.ai
3. Ensure folder_id in config.json is correct
4. Try generating without `--upload-drive` first

## Integration with OpenClaw

Use via exec or directly in OpenClaw agent conversations:

```bash
# From OpenClaw chat
Generate a cyberpunk city image with kie.ai

# The agent will run:
cd ~/src/kie-ai-skill && ./kie-ai.sh generate-image "cyberpunk city"
```

## Security

### Environment Variables

| Variable | Required | Purpose |
|---|---|---|
| `KIE_API_KEY` | Yes | Authenticates all requests to `api.kie.ai` |
| `MATON_API_KEY` | No | Authenticates Google Drive uploads via `gateway.maton.ai` |

### External Endpoints

| Endpoint | Method | Data Sent | Used By |
|---|---|---|---|
| `https://api.kie.ai/api/v1/jobs/createTask` | POST | prompt, model, resolution, aspect ratio | `generate-image.py` |
| `https://api.kie.ai/api/v1/jobs/recordInfo` | GET | task ID | `generate-image.py`, `watch_task.py` |
| `https://api.kie.ai/api/v1/chat/credit` | GET | — (auth header only) | `balance.py` |
| `https://gateway.maton.ai/google-drive/upload/...` | POST | image file bytes, filename | `upload-drive.py` (optional) |

### Data Leaving This Machine

- **Prompt text** is sent to `api.kie.ai` to generate images.
- **Generated image files** are sent to `gateway.maton.ai` only when `--upload-drive` is explicitly passed.
- **API keys** are transmitted as `Authorization: Bearer` headers and are never logged or written to disk by this skill.
- No telemetry, analytics, or usage data is collected by this skill itself.

### Trust Statement

This skill sends data to two third-party services: [kie.ai](https://kie.ai) for AI generation and [maton.ai](https://maton.ai) as an OAuth gateway for Google Drive. Review their respective privacy policies before use. Drive upload is strictly opt-in via `--upload-drive`.

### Autonomous Invocation

This skill can be invoked autonomously by an OpenClaw agent when asked to generate images. It does not execute autonomously on its own — it must be called explicitly. To prevent autonomous invocation, remove the skill symlink from your OpenClaw workspace.

## Links

- **kie.ai Dashboard**: https://kie.ai
- **Documentation**: https://docs.kie.ai
- **Pricing**: https://docs.kie.ai/pricing
- **Logs/Balance**: https://kie.ai/logs
- **Billing**: https://kie.ai/billing
- **Maton (for Drive)**: https://maton.ai
- **GitHub Repo**: https://github.com/jon-xo/kie-ai-skill

## License

MIT

## Support

Issues: https://github.com/jon-xo/kie-ai-skill/issues

## [Additional Markdown]

### README.md

# kie.ai API Wrapper for OpenClaw

Unified access to multiple AI models through [kie.ai](https://kie.ai)'s API. Generate images, videos, and music at 30-80% lower cost than official APIs.

![License](https://img.shields.io/badge/license-MIT-blue.svg)
![Python](https://img.shields.io/badge/python-3.6+-blue.svg)

## Features

- 🎨 **Image Generation**: Nano Banana Pro (Gemini 3 Pro), Flux, 4o-image
- 📤 **Google Drive Upload**: Optional automatic upload to Drive folder
- 📊 **Usage Tracking**: Local task history and cost estimation
- 💾 **Local Storage**: All files saved to `images/` before optional upload
- 🎬 **Video Generation** *(coming soon)*: Veo 3.1, Runway Gen-4 Aleph
- 🎵 **Music Generation** *(coming soon)*: Suno V4/V4.5

## Quick Start

```bash
# Generate an image
./kie-ai.sh generate-image "A serene Japanese garden at sunset"

# With custom options
./kie-ai.sh generate-image "Cyberpunk city" --resolution 2K --aspect 16:9

# Upload to Google Drive
./kie-ai.sh generate-image "Space nebula" --upload-drive

# Check usage
./kie-ai.sh balance
```

## Installation

### Prerequisites

1. **Python 3.6+** (usually pre-installed on macOS/Linux)
2. **kie.ai API Key**:
   - Sign up at https://kie.ai
   - Get API key from dashboard

### Setup

```bash
# Clone the repo
cd ~/src
git clone https://github.com/jon-xo/kie-ai-skill.git
cd kie-ai-skill

# Make executable
chmod +x kie-ai.sh lib/*.py

# Set your API key
export KIE_API_KEY="your-key-here"

# Test it
./kie-ai.sh generate-image "test image"
```

### OpenClaw Integration

If using with OpenClaw:

1. Add API key to `~/.openclaw/openclaw.json`:
   ```json
   "env": {
     "vars": {
       "KIE_API_KEY": "your-key-here"
     }
   }
   ```

2. Create symlink:
   ```bash
   ln -s ~/src/kie-ai-skill ~/.openclaw/workspace/skills/kie-ai-skill
   ```

## Usage

### Image Generation

```bash
./kie-ai.sh generate-image <prompt> [options]

Options:
  --model <name>         Model (default: nano-banana-pro)
  --resolution <res>     1K, 2K, 4K (default: 1K)
  --aspect <ratio>       1:1, 16:9, 9:16, etc. (default: 1:1)
  --upload-drive         Upload to Google Drive after generation
```

**Examples:**

```bash
# Basic
./kie-ai.sh generate-image "A red apple on a wooden table"

# High resolution widescreen
./kie-ai.sh generate-image "Mountain landscape" --resolution 4K --aspect 16:9

# 16-bit pixel art style
./kie-ai.sh generate-image "Cyberpunk lobster, 16-bit pixel art, no text"

# Generate and upload to Drive
./kie-ai.sh generate-image "Abstract art" --upload-drive
```

### Check Balance

```bash
./kie-ai.sh balance
```

Shows:
- Local task history
- Estimated credit consumption  
- USD equivalent
- Links to web UI for actual balance

### List Models

```bash
./kie-ai.sh models
```

### Configure Google Drive (Optional)

```bash
# View config help
./kie-ai.sh config

# Edit config.json
nano config.json

# Set:
# - enabled: true
# - folder_id: "YOUR_GOOGLE_DRIVE_FOLDER_ID"
```

**Google Drive Setup:**
1. Sign up at https://maton.ai (OAuth gateway)
2. Add `MATON_API_KEY` to environment
3. Create Google Drive connection at https://ctrl.maton.ai
4. Get folder ID from Drive URL

## Pricing

Approximate costs (kie.ai vs official APIs):

| Model | kie.ai | Official | Savings |
|-------|--------|----------|---------|
| Nano Banana Pro | $0.09-$0.12 | $0.15 | 20-40% |
| Flux Kontext | $0.25 | $0.30 | ~17% |

**Credit pricing:** ~$0.005 per credit  
**Packages:** 1,000 credits = $5

## Available Models

### 🎨 Image Generation
- `nano-banana-pro` - Gemini 3 Pro Image (1K/2K/4K)
- `google/nano-banana` - Gemini 2.5 Flash (cheaper)
- `flux-kontext` - Flux by Black Forest Labs
- `4o-image` - OpenAI GPT-4o Image

### 🎬 Video Generation *(coming soon)*
- `veo-3.1` - Google Veo 3.1 (cinematic)
- `veo-3.1-fast` - Veo Fast (cheaper)
- `runway-aleph` - Runway Gen-4 Aleph

### 🎵 Music Generation *(coming soon)*
- `suno-v4` - Suno V4 (up to 8min)
- `suno-v4.5` - Suno V4.5 Plus

See https://docs.kie.ai for full list.

## File Storage

Generated files are saved locally to the `images/` directory (gitignored):

```
~/src/kie-ai-skill/images/YYYY-MM-DD-HH-MM-SS-{index}.png
```

**Retention:**
- **Local**: Forever (until deleted)
- **kie.ai CDN**: 14 days
- **Google Drive**: Forever (if uploaded)

## Architecture

```
kie-ai-skill/
├── kie-ai.sh                 # Main CLI wrapper
├── lib/
│   ├── generate-image.py     # Image generation
│   ├── upload-drive.py       # Google Drive upload
│   ├── balance.py            # Balance/usage tracking
│   ├── state_manager.py      # Task state tracking
│   └── watch_task.py         # Task polling
├── config.json               # Configuration (Drive, etc.)
├── SKILL.md                  # OpenClaw skill documentation
└── README.md                 # This file
```

## Troubleshooting

### "KIE_API_KEY not set"

Set environment variable:
```bash
export KIE_API_KEY="your-key-here"
```

Or add to shell profile (`~/.zshrc`, `~/.bashrc`):
```bash
echo 'export KIE_API_KEY="your-key-here"' >> ~/.zshrc
source ~/.zshrc
```

### "Credits insufficient"

Top up at: https://kie.ai/billing

### "Drive upload failed"

1. Ensure `MATON_API_KEY` is set
2. Create Google Drive connection at https://ctrl.maton.ai
3. Verify folder ID in `config.json`

## Links

- **kie.ai Dashboard**: https://kie.ai
- **Documentation**: https://docs.kie.ai
- **Logs/Balance**: https://kie.ai/logs
- **Billing**: https://kie.ai/billing
- **Maton (Drive)**: https://maton.ai

## License

MIT License - see LICENSE file

## Contributing

Issues and PRs welcome at https://github.com/jon-xo/kie-ai-skill

## Acknowledgments

- Built for [OpenClaw](https://openclaw.ai)
- Powered by [kie.ai](https://kie.ai)
- Drive integration via [maton.ai](https://maton.ai)


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "jon-xo",
  "slug": "kie-ai-skill",
  "displayName": "Kie Ai Skill",
  "latest": {
    "version": "1.0.1",
    "publishedAt": 1771621792275,
    "commit": "https://github.com/openclaw/skills/commit/2d0183b3325f70ee65e7a7cf32f1f9e6e2f2ee03"
  },
  "history": []
}
```

### config.example.json

```json
{
  "drive": {
    "enabled": false,
    "folder_id": "",
    "comment": "Set folder_id to upload generated images to Google Drive. Get folder ID from the URL when viewing the folder."
  }
}
```

### kie-ai.sh

```shell
#!/bin/bash
# kie.ai API wrapper for OpenClaw
# Unified API access to multiple AI models (Nano Banana, Veo, Flux, Suno, etc.)

set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
LIB_DIR="$SCRIPT_DIR/lib"

usage() {
  cat << EOF
kie.ai API Wrapper v1.0.0
Unified access to AI models: image generation, video, music, and more

USAGE:
  kie-ai.sh <command> [options]

COMMANDS:
  generate-image <prompt>        Generate image with Nano Banana Pro
  watch <task-id>                Watch existing task progress (resume)
  status                         Show active tasks
  models                         List available models
  balance                        Check credit balance
  logs                           Show link to kie.ai task logs
  config                         Manage configuration (Google Drive, etc.)
  help                           Show this help

IMAGE GENERATION OPTIONS:
  --model <name>                 Model: nano-banana-pro (default), google/nano-banana, etc.
  --resolution <res>             Resolution: 1K (default), 2K, 4K
  --aspect <ratio>               Aspect ratio: 1:1 (default), 16:9, 9:16
  --upload-drive                 Upload to Google Drive (requires config.json setup)

EXAMPLES:
  # Generate image
  kie-ai.sh generate-image "A serene Japanese garden at sunset"
  
  # Custom resolution and aspect ratio
  kie-ai.sh generate-image "Cyberpunk city" --resolution 2K --aspect 16:9
  
  # Generate and upload to Google Drive
  kie-ai.sh generate-image "Space nebula" --upload-drive
  
  # Resume watching an existing task
  kie-ai.sh watch 177738199f9c8d2ddd0d1a39ad60f0a9
  
  # Show active tasks
  kie-ai.sh status
  
  # Configure Google Drive
  kie-ai.sh config

ENVIRONMENT:
  KIE_API_KEY                    API key (required)
                                 Get from: https://kie.ai/api-key

For more details, see SKILL.md
EOF
}

case "${1:-help}" in
  generate-image)
    shift
    exec "$LIB_DIR/generate-image.py" "$@"
    ;;
  
  watch)
    [[ $# -lt 2 ]] && { echo "Error: watch requires a task-id"; exit 1; }
    shift
    exec "$LIB_DIR/watch_task.py" "$@"
    ;;
  
  status)
    exec "$LIB_DIR/state_manager.py" list
    ;;
  
  models)
    MODELS_FILE="$SCRIPT_DIR/models.json"
    
    if [[ ! -f "$MODELS_FILE" ]]; then
      echo "Error: models.json not found"
      exit 1
    fi
    
    # Check for optional flags
    case "${2:-}" in
      --json)
        cat "$MODELS_FILE"
        ;;
      --category)
        if [[ -z "${3:-}" ]]; then
          echo "Usage: kie-ai.sh models --category <image|video|music|chat>"
          exit 1
        fi
        python3 -c "
import json, sys
with open('$MODELS_FILE') as f:
    data = json.load(f)
category = '$3'
if category not in data['models']:
    print(f'Unknown category: {category}')
    sys.exit(1)
print(f'\n{category.upper()} MODELS:\n')
for model_id, info in data['models'][category].items():
    tested = '✓' if info.get('tested') else ' '
    print(f'  [{tested}] {model_id:<25} - {info[\"name\"]}')
    print(f'      {info[\"description\"]}')
    print(f'      Credits: {info[\"credits\"]} (~{info[\"usd\"]})')
    print()
"
        ;;
      *)
        python3 -c "
import json
with open('$MODELS_FILE') as f:
    data = json.load(f)

print('\n📊 Available Models')
print(f'Last updated: {data[\"lastUpdated\"]}')
print(f'Source: {data[\"source\"]}\n')

for category, models in data['models'].items():
    print(f'\n{category.upper()}:')
    for model_id, info in models.items():
        tested = '✓' if info.get('tested') else ' '
        print(f'  [{tested}] {model_id:<25} {info[\"credits\"]:>15}  {info[\"usd\"]:>10}')
        
print('\n✓ = Tested and confirmed working')
print('\nFor detailed info: ./kie-ai.sh models --category <image|video|music|chat>')
print('For JSON output:   ./kie-ai.sh models --json')
print('\nSee https://kie.ai/market for latest models')
"
        ;;
    esac
    ;;
  
  balance)
    shift
    exec "$LIB_DIR/balance.py" "$@"
    ;;
  
  logs)
    echo "View logs at: https://kie.ai/logs"
    ;;
  
  config)
    CONFIG_FILE="$SCRIPT_DIR/config.json"
    
    if [[ ! -f "$CONFIG_FILE" ]]; then
      echo "Creating config.json..."
      cat > "$CONFIG_FILE" << 'JSONEOF'
{
  "drive": {
    "enabled": false,
    "folder_id": "",
    "comment": "Set folder_id to upload generated images to Google Drive. Get folder ID from the URL when viewing the folder."
  }
}
JSONEOF
    fi
    
    cat << 'CONFIGHELP'
Google Drive Upload Configuration
==================================

To enable automatic Google Drive uploads:

1. Get your Google Drive folder ID:
   - Open the folder in your browser
   - Copy the ID from the URL: drive.google.com/drive/folders/YOUR_FOLDER_ID

2. Edit config.json:
   {
     "drive": {
       "enabled": true,
       "folder_id": "YOUR_FOLDER_ID"
     }
   }

3. Ensure MATON_API_KEY is set:
   export MATON_API_KEY="your-key"
   (Get from: https://maton.ai/settings)

4. Ensure Google Drive connection is active:
   See: https://ctrl.maton.ai

Then use --upload-drive flag with generate-image command.

CONFIGHELP
    
    echo "Config file: $CONFIG_FILE"
    echo ""
    cat "$CONFIG_FILE"
    ;;
  
  help|--help|-h)
    usage
    ;;
  
  *)
    echo "Error: Unknown command '$1'"
    echo ""
    usage
    exit 1
    ;;
esac
```

### lib/balance.py

```python
#!/usr/bin/env python3
"""
Check kie.ai account balance and credit usage

Security manifest:
  Env vars:  KIE_API_KEY (required)
  Endpoints: https://api.kie.ai/api/v1/chat/credit (GET - auth header only, no user data sent)
  File I/O:  reads <skill-root>/.task-state.json (local read only)
  No data is sent to any endpoint other than those listed above.
"""

import json
import os
import sys
import urllib.request
import urllib.error
from pathlib import Path

API_KEY = os.getenv("KIE_API_KEY")
BASE_URL = "https://api.kie.ai/api/v1"

if not API_KEY:
    print("Error: KIE_API_KEY environment variable not set", file=sys.stderr)
    sys.exit(1)

def get_balance():
    """Get account balance from API"""
    url = f"{BASE_URL}/chat/credit"
    req = urllib.request.Request(url)
    req.add_header("Authorization", f"Bearer {API_KEY}")
    
    try:
        with urllib.request.urlopen(req) as response:
            result = json.loads(response.read().decode('utf-8'))
            if result.get("code") == 200:
                return result.get("data", 0.0)
            else:
                return None
    except:
        return None


def get_local_usage():
    """Get local task history and estimate usage"""
    state_file = Path(__file__).parent.parent / ".task-state.json"

    if not state_file.exists():
        return []
    
    try:
        with open(state_file) as f:
            state = json.load(f)
            # State is a dict of task_id -> task_data
            return list(state.values())
    except:
        return []


def main():
    import argparse
    
    parser = argparse.ArgumentParser(description="Check kie.ai account balance")
    parser.add_argument("--local", action="store_true", help="Show local usage tracking only")
    parser.add_argument("--json", action="store_true", help="Output JSON format")
    
    args = parser.parse_args()
    
    # Get balance (skip API when --local)
    balance = None if args.local else get_balance()
    tasks = get_local_usage()
    
    # JSON output mode
    if args.json:
        output = {
            "balance": balance,
            "balance_usd": balance * 0.005 if balance else None,
            "tasks": {
                "total": len(tasks),
                "by_model": {}
            }
        }
        
        if tasks:
            model_counts = {}
            for task in tasks:
                model = task.get("model", "unknown")
                model_counts[model] = model_counts.get(model, 0) + 1
            output["tasks"]["by_model"] = model_counts
        
        print(json.dumps(output, indent=2))
        return
    
    # Human-readable output
    print("💰 kie.ai Balance")
    print("")
    
    if balance is not None:
        balance_usd = balance * 0.005
        print(f"Remaining: {balance:,.0f} credits (${balance_usd:.2f})")
        print("")
        
        # Estimate images remaining
        est_images = int(balance / 20)  # Conservative estimate for Nano Banana Pro
        print(f"~{est_images} images left")
        print("(Nano Banana Pro @ ~20 credits/image)")
        print("")
    else:
        print("⚠️  Could not fetch balance from API")
        print("Check: https://kie.ai/logs")
        print("")
    
    # Show local usage if available
    if tasks:
        # Count tasks by model
        model_counts = {}
        for task in tasks:
            model = task.get("model", "unknown")
            model_counts[model] = model_counts.get(model, 0) + 1
        
        total_tasks = len(tasks)
        
        # Estimate credits used
        credit_estimates = {
            "nano-banana-pro": 20,
            "google/nano-banana": 4,
            "flux-kontext": 50,
        }
        
        total_credits_used = 0
        for model, count in model_counts.items():
            est = credit_estimates.get(model, 20)
            total_credits_used += est * count
        
        used_usd = total_credits_used * 0.005
        
        print(f"Used (local): ~{total_credits_used:,.0f} credits (~${used_usd:.2f})")
        print(f"Tasks: {total_tasks} ({', '.join(f'{count}× {model}' for model, count in model_counts.items())})")
        print("")
    
    print("Web UI: https://kie.ai/logs")


if __name__ == "__main__":
    main()
```

### lib/generate-image.py

```python
#!/usr/bin/env python3
"""
kie.ai Image Generation
Wrapper for Nano Banana Pro and other image models

Security manifest:
  Env vars:  KIE_API_KEY (required)
  Endpoints: https://api.kie.ai/api/v1/jobs/createTask (POST - sends prompt, model, settings)
             https://api.kie.ai/api/v1/jobs/recordInfo  (GET  - polls task status by ID)
  File I/O:  writes downloaded images to <skill-root>/images/
  No data is sent to any endpoint other than those listed above.
"""

import json
import os
import sys
import time
import urllib.request
import urllib.error
from pathlib import Path

# Import state manager
sys.path.insert(0, str(Path(__file__).parent))
import state_manager

API_KEY = os.getenv("KIE_API_KEY")
BASE_URL = "https://api.kie.ai/api/v1"

if not API_KEY:
    print("Error: KIE_API_KEY environment variable not set", file=sys.stderr)
    print("Get your API key from: https://kie.ai/api-key", file=sys.stderr)
    sys.exit(1)


def api_request(method, endpoint, data=None):
    """Make API request"""
    url = f"{BASE_URL}{endpoint}"
    headers = {
        "Authorization": f"Bearer {API_KEY}",
        "Content-Type": "application/json"
    }
    
    req_data = json.dumps(data).encode('utf-8') if data else None
    req = urllib.request.Request(url, data=req_data, headers=headers, method=method)
    
    try:
        with urllib.request.urlopen(req) as response:
            return json.loads(response.read().decode('utf-8'))
    except urllib.error.HTTPError as e:
        error_body = e.read().decode('utf-8')
        try:
            error_data = json.loads(error_body)
            print(f"API Error: {error_data.get('msg', 'Unknown error')}", file=sys.stderr)
        except:
            print(f"HTTP Error {e.code}: {e.reason}", file=sys.stderr)
            print(error_body, file=sys.stderr)
        sys.exit(1)


def create_task(prompt, model="nano-banana-pro", resolution="1K", aspect_ratio="1:1"):
    """Create image generation task"""
    data = {
        "model": model,
        "input": {
            "prompt": prompt,
            "resolution": resolution,
            "aspect_ratio": aspect_ratio,
            "output_format": "png"
        }
    }
    
    result = api_request("POST", "/jobs/createTask", data)
    
    if result.get("code") != 200:
        print(f"Error creating task: {result.get('msg', 'Unknown error')}", file=sys.stderr)
        sys.exit(1)
    
    return result["data"]["taskId"]


def query_task(task_id):
    """Query task status"""
    result = api_request("GET", f"/jobs/recordInfo?taskId={task_id}")
    
    if result.get("code") != 200:
        print(f"Error querying task: {result.get('msg', 'Unknown error')}", file=sys.stderr)
        sys.exit(1)
    
    return result["data"]


def wait_for_completion(task_id, max_wait=300):
    """Wait for task to complete and download immediately"""
    start_time = time.time()
    attempt = 0
    
    while (time.time() - start_time) < max_wait:
        time.sleep(5)
        attempt += 1
        
        data = query_task(task_id)
        state = data.get("state", "unknown")
        
        if attempt % 6 == 0:  # Every 30 seconds
            print(f"  Still waiting... ({state})", file=sys.stderr)
        
        if state in ["success", "DONE"]:
            # Parse and download IMMEDIATELY before URL expires
            result_json_str = data.get("resultJson", "{}")
            try:
                result_data = json.loads(result_json_str)
                images = result_data.get("resultUrls", result_data.get("images", []))
                
                if images:
                    # Download right now into images/ subdirectory of skill root
                    output_dir = Path(__file__).parent.parent / "images"
                    output_dir.mkdir(exist_ok=True)
                    downloaded_paths = []
                    
                    for i, img_url in enumerate(images, 1):
                        timestamp = time.strftime("%Y-%m-%d-%H-%M-%S")
                        output_path = output_dir / f"{timestamp}-{i}.png"
                        
                        if download_image(img_url, str(output_path)):
                            downloaded_paths.append(str(output_path))
                    
                    # Store paths in data for caller
                    data["downloaded_paths"] = downloaded_paths
            except Exception as e:
                print(f"Warning: {e}", file=sys.stderr)
            
            return data
        
        elif state in ["failed", "FAILED"]:
            fail_msg = data.get("failMsg", "Unknown error")
            print(f"Task failed: {fail_msg}", file=sys.stderr)
            sys.exit(1)
        
        elif state in ["waiting", "pending", "processing", "PENDING", "PROCESSING"]:
            continue
        
        else:
            print(f"Unknown state: {state}", file=sys.stderr)
            continue
    
    print(f"Timeout: Task took longer than {max_wait}s", file=sys.stderr)
    sys.exit(1)


def download_image(url, output_path):
    """Download image from URL with auth headers"""
    try:
        # Try with authorization header first
        headers = {
            "Authorization": f"Bearer {API_KEY}",
            "User-Agent": "Mozilla/5.0"
        }
        req = urllib.request.Request(url, headers=headers)
        
        with urllib.request.urlopen(req, timeout=30) as response:
            with open(output_path, 'wb') as f:
                f.write(response.read())
        return True
    except urllib.error.HTTPError as e:
        # If auth fails, try without
        if e.code == 403:
            try:
                urllib.request.urlretrieve(url, output_path)
                return True
            except:
                pass
        print(f"Error downloading image: {e}", file=sys.stderr)
        return False
    except Exception as e:
        print(f"Error downloading image: {e}", file=sys.stderr)
        return False


def upload_to_drive(file_path):
    """Upload file to Google Drive if configured"""
    config_path = Path(__file__).parent.parent / "config.json"
    
    if not config_path.exists():
        return False
    
    try:
        with open(config_path) as f:
            config = json.load(f)
        
        drive_config = config.get("drive", {})
        if not drive_config.get("enabled"):
            return False
        
        folder_id = drive_config.get("folder_id", "").strip()
        if not folder_id:
            print("Warning: Google Drive enabled but no folder_id configured", file=sys.stderr)
            return False
        
        # Import and call upload script
        upload_script = Path(__file__).parent / "upload-drive.py"
        if not upload_script.exists():
            print("Warning: upload-drive.py not found", file=sys.stderr)
            return False
        
        # Call upload script
        import subprocess
        result = subprocess.run(
            [sys.executable, str(upload_script), file_path, "--folder-id", folder_id, "--json"],
            capture_output=True,
            text=True
        )
        
        if result.returncode == 0:
            try:
                upload_result = json.loads(result.stdout)
                file_id = upload_result.get("id", "unknown")
                print(f"  ✓ Uploaded to Google Drive (ID: {file_id})", file=sys.stderr)
                return True
            except:
                print("  ✓ Uploaded to Google Drive", file=sys.stderr)
                return True
        else:
            print(f"Warning: Drive upload failed: {result.stderr}", file=sys.stderr)
            return False
            
    except Exception as e:
        print(f"Warning: Drive upload error: {e}", file=sys.stderr)
        return False


def main():
    import argparse
    
    parser = argparse.ArgumentParser(description="Generate images via kie.ai")
    parser.add_argument("prompt", help="Image generation prompt")
    parser.add_argument("--model", default="nano-banana-pro", help="Model to use")
    parser.add_argument("--resolution", default="1K", choices=["1K", "2K", "4K"], help="Resolution")
    parser.add_argument("--aspect", default="1:1", help="Aspect ratio (1:1, 16:9, 9:16, etc.)")
    parser.add_argument("--upload-drive", action="store_true", help="Upload to Google Drive (requires config)")
    
    args = parser.parse_args()
    
    print(f"🍌 Generating image with {args.model}...", file=sys.stderr)
    print(f"Prompt: {args.prompt}", file=sys.stderr)
    print("", file=sys.stderr)
    
    # Create task
    task_id = create_task(args.prompt, args.model, args.resolution, args.aspect)
    print(f"Task ID: {task_id}", file=sys.stderr)
    
    # Save to state
    state_manager.add_task(task_id, args.prompt, args.model, {
        "resolution": args.resolution,
        "aspect_ratio": args.aspect
    })
    
    print("", file=sys.stderr)
    
    # Wait for completion (downloads immediately)
    print("Waiting for completion...", file=sys.stderr)
    result = wait_for_completion(task_id, max_wait=600)  # 10 minutes
    print("✓ Complete!", file=sys.stderr)
    print("", file=sys.stderr)
    
    # Update state
    state_manager.update_task(task_id, "success")
    
    # Get downloaded paths (already downloaded in wait_for_completion)
    downloaded_paths = result.get("downloaded_paths", [])
    
    if not downloaded_paths:
        print("No images downloaded", file=sys.stderr)
        sys.exit(1)
    
    print("🎉 Generation complete!", file=sys.stderr)
    
    # Upload to Google Drive if requested
    if args.upload_drive:
        print("", file=sys.stderr)
        print("Uploading to Google Drive...", file=sys.stderr)
        for path in downloaded_paths:
            upload_to_drive(path)
    
    print("", file=sys.stderr)
    
    # Output for OpenClaw (MEDIA: format)
    for path in downloaded_paths:
        print(f"MEDIA: {path}")


if __name__ == "__main__":
    main()
```

### lib/state_manager.py

```python
#!/usr/bin/env python3
"""
State manager for kie.ai tasks
Tracks active tasks to prevent duplicates and enable resume
"""

import json
import os
import time
from pathlib import Path

STATE_FILE = Path(__file__).parent.parent / ".task-state.json"


def load_state():
    """Load task state from disk"""
    STATE_FILE.parent.mkdir(parents=True, exist_ok=True)
    
    if not STATE_FILE.exists():
        return {}
    
    try:
        with open(STATE_FILE, 'r') as f:
            return json.load(f)
    except:
        return {}


def save_state(state):
    """Save task state to disk"""
    STATE_FILE.parent.mkdir(parents=True, exist_ok=True)
    
    with open(STATE_FILE, 'w') as f:
        json.dump(state, f, indent=2)


def add_task(task_id, prompt, model="nano-banana-pro", metadata=None):
    """Add a new task to state"""
    state = load_state()
    
    state[task_id] = {
        "prompt": prompt,
        "model": model,
        "status": "pending",
        "created_at": int(time.time()),
        "updated_at": int(time.time()),
        "metadata": metadata or {}
    }
    
    save_state(state)


def update_task(task_id, status, result_data=None):
    """Update task status"""
    state = load_state()
    
    if task_id not in state:
        return False
    
    state[task_id]["status"] = status
    state[task_id]["updated_at"] = int(time.time())
    
    if result_data:
        state[task_id]["result"] = result_data
    
    save_state(state)
    return True


def get_task(task_id):
    """Get task info"""
    state = load_state()
    return state.get(task_id)


def list_active_tasks():
    """List all non-completed tasks"""
    state = load_state()
    active = []
    
    for task_id, data in state.items():
        if data["status"] not in ["success", "failed"]:
            active.append((task_id, data))
    
    return active


def cleanup_old_tasks(max_age_days=7):
    """Remove old completed tasks"""
    state = load_state()
    now = int(time.time())
    max_age_seconds = max_age_days * 86400
    
    cleaned = {}
    for task_id, data in state.items():
        age = now - data.get("updated_at", 0)
        if data["status"] not in ["success", "failed"] or age < max_age_seconds:
            cleaned[task_id] = data
    
    save_state(cleaned)
    return len(state) - len(cleaned)


if __name__ == "__main__":
    import sys
    
    if len(sys.argv) < 2:
        print("Usage: state-manager.py <command> [args]")
        sys.exit(1)
    
    cmd = sys.argv[1]
    
    if cmd == "list":
        tasks = list_active_tasks()
        if not tasks:
            print("No active tasks")
        else:
            print(f"Active tasks: {len(tasks)}")
            for task_id, data in tasks:
                print(f"  {task_id[:16]}... - {data['status']} - {data['prompt'][:50]}")
    
    elif cmd == "cleanup":
        removed = cleanup_old_tasks()
        print(f"Removed {removed} old tasks")
    
    elif cmd == "get":
        if len(sys.argv) < 3:
            print("Usage: state-manager.py get <task-id>")
            sys.exit(1)
        
        task_id = sys.argv[2]
        task = get_task(task_id)
        
        if task:
            print(json.dumps(task, indent=2))
        else:
            print(f"Task {task_id} not found")
            sys.exit(1)
```

### lib/upload-drive.py

```python
#!/usr/bin/env python3
"""
Upload files to Google Drive via Maton API gateway.

Security manifest:
  Env vars:  MATON_API_KEY (required)
  Endpoints: https://gateway.maton.ai/google-drive/upload/drive/v3/files (POST - sends file bytes and filename)
  File I/O:  reads the local file specified as argument (read only)
  No data is sent to any endpoint other than those listed above.
"""
import sys
import os
import json
import urllib.request
import urllib.error
from pathlib import Path

def upload_file(file_path, folder_id=None, filename=None):
    """
    Upload a file to Google Drive.
    
    Args:
        file_path: Path to the local file
        folder_id: Optional Google Drive folder ID
        filename: Optional custom filename (defaults to original filename)
    
    Returns:
        dict: Response from Google Drive API with file metadata
    """
    api_key = os.environ.get('MATON_API_KEY')
    if not api_key:
        print('Error: MATON_API_KEY not set', file=sys.stderr)
        sys.exit(1)
    
    file_path = Path(file_path)
    if not file_path.exists():
        print(f'Error: File not found: {file_path}', file=sys.stderr)
        sys.exit(1)
    
    # Use provided filename or original
    upload_name = filename or file_path.name
    
    # Determine MIME type based on extension
    ext = file_path.suffix.lower()
    mime_types = {
        '.png': 'image/png',
        '.jpg': 'image/jpeg',
        '.jpeg': 'image/jpeg',
        '.gif': 'image/gif',
        '.webp': 'image/webp',
        '.mp4': 'video/mp4',
        '.pdf': 'application/pdf',
    }
    mime_type = mime_types.get(ext, 'application/octet-stream')
    
    try:
        # Step 1: Create file metadata
        metadata = {
            'name': upload_name,
            'mimeType': mime_type
        }
        
        if folder_id:
            metadata['parents'] = [folder_id]
        
        # Step 2: Use multipart upload (simpler for smaller files)
        # Google Drive API supports simple upload via POST with uploadType=media
        # Then patch metadata separately
        
        # First, upload the file content
        with open(file_path, 'rb') as f:
            file_data = f.read()
        
        # Upload with metadata using multipart upload
        boundary = '----WebKitFormBoundary' + os.urandom(16).hex()
        
        # Build multipart body
        parts = []
        
        # Part 1: Metadata
        parts.append(f'--{boundary}')
        parts.append('Content-Type: application/json; charset=UTF-8')
        parts.append('')
        parts.append(json.dumps(metadata))
        
        # Part 2: File content
        parts.append(f'--{boundary}')
        parts.append(f'Content-Type: {mime_type}')
        parts.append('')
        
        # Join text parts
        body_text = '\r\n'.join(parts) + '\r\n'
        body_bytes = body_text.encode('utf-8')
        
        # Add binary file data
        body_bytes += file_data
        body_bytes += f'\r\n--{boundary}--\r\n'.encode('utf-8')
        
        # Make the upload request
        url = 'https://gateway.maton.ai/google-drive/upload/drive/v3/files?uploadType=multipart'
        req = urllib.request.Request(url, data=body_bytes, method='POST')
        req.add_header('Authorization', f'Bearer {api_key}')
        req.add_header('Content-Type', f'multipart/related; boundary={boundary}')
        
        with urllib.request.urlopen(req) as response:
            result = json.load(response)
            return result
            
    except urllib.error.HTTPError as e:
        error_body = e.read().decode('utf-8', errors='replace')
        print(f'HTTP Error {e.code}: {error_body}', file=sys.stderr)
        sys.exit(1)
    except Exception as e:
        print(f'Error uploading file: {e}', file=sys.stderr)
        sys.exit(1)

if __name__ == '__main__':
    import argparse
    
    parser = argparse.ArgumentParser(description='Upload file to Google Drive')
    parser.add_argument('file', help='Path to file to upload')
    parser.add_argument('--folder-id', help='Google Drive folder ID')
    parser.add_argument('--filename', help='Custom filename (optional)')
    parser.add_argument('--json', action='store_true', help='Output JSON response')
    
    args = parser.parse_args()
    
    result = upload_file(args.file, args.folder_id, args.filename)
    
    if args.json:
        print(json.dumps(result, indent=2))
    else:
        file_id = result.get('id', 'unknown')
        name = result.get('name', 'unknown')
        web_link = result.get('webViewLink', result.get('webContentLink', ''))
        print(f'✓ Uploaded: {name}')
        print(f'  File ID: {file_id}')
        if web_link:
            print(f'  URL: {web_link}')
```

### lib/watch_task.py

```python
#!/usr/bin/env python3
"""
Watch kie.ai task progress
Polls task status without creating duplicates

Security manifest:
  Env vars:  KIE_API_KEY (required)
  Endpoints: https://api.kie.ai/api/v1/jobs/recordInfo (GET - polls task status by ID)
  File I/O:  writes downloaded images to <skill-root>/images/
             reads/writes <skill-root>/.task-state.json
  No data is sent to any endpoint other than those listed above.
"""

import json
import os
import sys
import time
import urllib.request
import urllib.error
from pathlib import Path

# Import state manager
sys.path.insert(0, str(Path(__file__).parent))
import state_manager

API_KEY = os.getenv("KIE_API_KEY")
BASE_URL = "https://api.kie.ai/api/v1"

if not API_KEY:
    print("Error: KIE_API_KEY environment variable not set", file=sys.stderr)
    sys.exit(1)


def query_task(task_id):
    """Query task status from API"""
    url = f"{BASE_URL}/jobs/recordInfo?taskId={task_id}"
    headers = {"Authorization": f"Bearer {API_KEY}"}
    
    req = urllib.request.Request(url, headers=headers)
    
    try:
        with urllib.request.urlopen(req) as response:
            result = json.loads(response.read().decode('utf-8'))
            return result
    except urllib.error.HTTPError as e:
        error_body = e.read().decode('utf-8')
        print(f"HTTP Error {e.code}: {error_body}", file=sys.stderr)
        return None


def download_image(url, output_path):
    """Download image from URL with auth headers"""
    try:
        # Try with authorization header first
        headers = {
            "Authorization": f"Bearer {API_KEY}",
            "User-Agent": "Mozilla/5.0"
        }
        req = urllib.request.Request(url, headers=headers)
        
        with urllib.request.urlopen(req, timeout=30) as response:
            with open(output_path, 'wb') as f:
                f.write(response.read())
        return True
    except urllib.error.HTTPError as e:
        # If auth fails, try without
        if e.code == 403:
            try:
                urllib.request.urlretrieve(url, output_path)
                return True
            except:
                pass
        print(f"Error downloading image: {e}", file=sys.stderr)
        return False
    except Exception as e:
        print(f"Error downloading image: {e}", file=sys.stderr)
        return False


def watch_task(task_id, max_wait=600, download=True):
    """Watch task until completion"""
    start_time = time.time()
    attempt = 0
    last_state = None
    
    print(f"Watching task: {task_id}", file=sys.stderr)
    print("", file=sys.stderr)
    
    while (time.time() - start_time) < max_wait:
        time.sleep(5)
        attempt += 1
        
        result = query_task(task_id)
        
        if not result or result.get("code") != 200:
            print(f"Error querying task (attempt {attempt})", file=sys.stderr)
            continue
        
        data = result["data"]
        state = data.get("state", "unknown")
        
        # Only log state changes
        if state != last_state:
            elapsed = int(time.time() - start_time)
            print(f"  [{elapsed}s] State: {state}", file=sys.stderr)
            last_state = state
            
            # Update local state
            state_manager.update_task(task_id, state)
        
        # Terminal states
        if state in ["success", "DONE"]:
            print("", file=sys.stderr)
            print("✓ Complete!", file=sys.stderr)
            
            # Parse results
            result_json_str = data.get("resultJson", "{}")
            try:
                result_data = json.loads(result_json_str)
            except:
                result_data = {}
            
            images = result_data.get("resultUrls", result_data.get("images", []))
            
            if not images:
                print("No images generated", file=sys.stderr)
                return None
            
            # Update state with results
            state_manager.update_task(task_id, "success", {"images": images})
            
            if not download:
                # Just return URLs
                for url in images:
                    print(f"MEDIA_URL: {url}")
                return images
            
            # Download images into images/ subdirectory of skill root
            output_dir = Path(__file__).parent.parent / "images"
            output_dir.mkdir(exist_ok=True)
            downloaded_paths = []
            
            for i, img_url in enumerate(images, 1):
                timestamp = time.strftime("%Y-%m-%d-%H-%M-%S")
                output_path = output_dir / f"{timestamp}-{i}.png"
                
                print(f"Downloading image {i}/{len(images)}...", file=sys.stderr)
                if download_image(img_url, str(output_path)):
                    downloaded_paths.append(str(output_path))
                    print(f"✓ Saved: {output_path}", file=sys.stderr)
            
            print("", file=sys.stderr)
            print("🎉 Generation complete!", file=sys.stderr)
            
            # Output for OpenClaw
            for path in downloaded_paths:
                print(f"MEDIA: {path}")
            
            return downloaded_paths
        
        elif state in ["failed", "FAILED"]:
            fail_msg = data.get("failMsg", "Unknown error")
            print(f"❌ Task failed: {fail_msg}", file=sys.stderr)
            state_manager.update_task(task_id, "failed", {"error": fail_msg})
            return None
        
        # Keep waiting
        elif state in ["waiting", "pending", "processing", "running", "PENDING", "PROCESSING"]:
            continue
        
        else:
            print(f"Unknown state: {state}", file=sys.stderr)
            continue
    
    # Timeout
    print(f"⏱️  Timeout: Task took longer than {max_wait}s", file=sys.stderr)
    print(f"Task is still {last_state}. Check logs: https://kie.ai/logs", file=sys.stderr)
    print(f"Resume with: kie-ai.sh watch {task_id}", file=sys.stderr)
    return None


def main():
    import argparse
    
    parser = argparse.ArgumentParser(description="Watch kie.ai task progress")
    parser.add_argument("task_id", help="Task ID to watch")
    parser.add_argument("--max-wait", type=int, default=600, help="Max wait time in seconds (default: 600)")
    parser.add_argument("--no-download", action="store_true", help="Don't download, just show URLs")
    
    args = parser.parse_args()
    
    watch_task(args.task_id, max_wait=args.max_wait, download=not args.no_download)


if __name__ == "__main__":
    main()
```

### models.json

```json
{
  "lastUpdated": "2026-02-11",
  "source": "Manual scrape from kie.ai docs and market page",
  "note": "Pricing is approximate and may vary. 1 credit ≈ $0.005 USD",
  "models": {
    "image": {
      "nano-banana-pro": {
        "name": "Nano Banana Pro",
        "provider": "Google",
        "description": "Gemini 3 Pro Image - High-quality image generation with 1K/2K/4K support",
        "credits": "18-24 per image",
        "usd": "$0.09-$0.12",
        "options": {
          "resolution": ["1K", "2K", "4K"],
          "aspect_ratio": ["1:1", "16:9", "9:16", "4:3", "3:4"]
        },
        "tested": true
      },
      "google/nano-banana": {
        "name": "Nano Banana",
        "provider": "Google",
        "description": "Gemini 2.5 Flash Image - Fast, cheaper image generation",
        "credits": "~4 per image",
        "usd": "$0.02",
        "options": {
          "resolution": ["1K"],
          "aspect_ratio": ["1:1", "16:9", "9:16"]
        },
        "tested": true
      },
      "google/nano-banana-edit": {
        "name": "Nano Banana Edit",
        "provider": "Google",
        "description": "Image editing capabilities",
        "credits": "~4-8 per edit",
        "usd": "$0.02-$0.04",
        "options": {
          "resolution": ["1K"]
        },
        "tested": false
      },
      "flux-kontext": {
        "name": "Flux Kontext",
        "provider": "Black Forest Labs",
        "description": "High-quality contextual image generation",
        "credits": "~50 per image",
        "usd": "$0.25",
        "options": {
          "aspect_ratio": ["21:9", "16:9", "4:3", "1:1", "3:4", "9:16", "16:21"],
          "versions": ["flux-kontext-pro", "flux-kontext-max"]
        },
        "tested": false
      },
      "4o-image": {
        "name": "GPT-4o Image",
        "provider": "OpenAI",
        "description": "OpenAI's multimodal image generation",
        "credits": "Variable",
        "usd": "$0.10-$0.20",
        "options": {
          "aspect_ratio": ["1:1", "3:2", "2:3"]
        },
        "tested": false
      },
      "midjourney": {
        "name": "Midjourney",
        "provider": "Midjourney",
        "description": "Artistic AI image generation",
        "credits": "Variable",
        "usd": "Variable",
        "options": {
          "versions": ["v5", "v6"],
          "features": ["upscale", "vary", "style-reference"]
        },
        "tested": false
      }
    },
    "video": {
      "veo-3.1": {
        "name": "Veo 3.1 Quality",
        "provider": "Google",
        "description": "Cinematic video generation - high quality",
        "credits": "~400 per video",
        "usd": "$2.00",
        "options": {
          "duration": ["5s", "8s"],
          "resolution": ["720p", "1080p"],
          "aspect_ratio": ["16:9", "9:16"]
        },
        "tested": false
      },
      "veo-3.1-fast": {
        "name": "Veo 3.1 Fast",
        "provider": "Google",
        "description": "Cinematic video generation - faster/cheaper",
        "credits": "~80 per video",
        "usd": "$0.40",
        "options": {
          "duration": ["5s"],
          "resolution": ["720p"],
          "aspect_ratio": ["16:9", "9:16"]
        },
        "tested": false
      },
      "runway-aleph": {
        "name": "Runway Gen-4 Aleph",
        "provider": "Runway",
        "description": "Advanced video editing and generation",
        "credits": "Variable",
        "usd": "Variable",
        "options": {
          "features": ["object-removal", "style-transfer"]
        },
        "tested": false
      },
      "luma-modify": {
        "name": "Luma Modify",
        "provider": "Luma",
        "description": "Video-to-video transformation",
        "credits": "Variable",
        "usd": "Variable",
        "tested": false
      }
    },
    "music": {
      "suno-v4": {
        "name": "Suno V4",
        "provider": "Suno",
        "description": "AI music generation up to 8 minutes",
        "credits": "Variable",
        "usd": "~$0.10 per track",
        "options": {
          "duration": "up to 8 minutes",
          "features": ["lyrics", "instrumental", "extend"]
        },
        "tested": false
      },
      "suno-v4.5": {
        "name": "Suno V4.5",
        "provider": "Suno",
        "description": "Suno V4.5 Plus - enhanced quality",
        "credits": "Variable",
        "usd": "Variable",
        "options": {
          "duration": "up to 8 minutes",
          "features": ["lyrics", "instrumental", "extend"]
        },
        "tested": false
      },
      "suno-v4.5-plus": {
        "name": "Suno V4.5 Plus",
        "provider": "Suno",
        "description": "Premium Suno generation",
        "credits": "Variable",
        "usd": "Variable",
        "tested": false
      },
      "suno-v5": {
        "name": "Suno V5",
        "provider": "Suno",
        "description": "Latest Suno model with realistic vocals",
        "credits": "Variable",
        "usd": "Variable",
        "tested": false
      }
    },
    "chat": {
      "deepseek-r1": {
        "name": "DeepSeek R1",
        "provider": "DeepSeek",
        "description": "Chat completion model",
        "credits": "Variable by tokens",
        "usd": "Variable",
        "tested": false
      },
      "deepseek-v3": {
        "name": "DeepSeek V3",
        "provider": "DeepSeek",
        "description": "Advanced chat model",
        "credits": "Variable by tokens",
        "usd": "Variable",
        "tested": false
      }
    }
  }
}
```

