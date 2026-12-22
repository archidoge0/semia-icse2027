# 🎨 Pollinations Image Generation Skill

A clean, modular, and user-friendly image generation tool powered by [Pollinations.ai](https://pollinations.ai).

## ✨ Features

- 🎁 **5,000 free images/month** with pollen grants
- 🔄 **Easy model switching** - change anytime
- 💾 **Persistent defaults** - remember your preferences
- 📊 **Clear model comparison** - quality, speed, cost
- 🔧 **Modular design** - easy to extend

## 🚀 Quick Start

### First Time Setup

```bash
# 1. Clone or copy the skill
cd pollinations-image/

# 2. (Optional) Configure your API key
cp .env.example .env
# Edit .env and add your key from https://enter.pollinations.ai

# 3. (Optional) Set your default model  
cp .user.conf.example .user.conf
# Edit .user.conf to change DEFAULT_IMAGE_MODEL

# 4. List all available models
./generate.sh models

# 5. Generate your first image
./generate.sh "a cute purple cat"
```

### Already Configured?

```bash
# List all available models
./generate.sh models

# Set your default model (optional)
./generate.sh set-model flux

# Generate an image
./generate.sh generate --prompt "a cute purple cat"

# Or use the shortcut
./generate.sh "a cute purple cat"
```

## 📋 Available Models

| Model | Type | Speed | Quality | Cost |
|-------|------|-------|---------|------|
| `flux` | 🎁 Free | ⚡⚡ | ⭐⭐⭐⭐⭐ | ~0.0002 pollen/img |
| `zimage` | 🎁 Free | ⚡ | ⭐⭐⭐⭐ | ~0.0002 pollen/img |
| `klein` | 💰 Paid | ⚡⚡ | ⭐⭐⭐⭐⭐ | ~0.008 pollen/img |
| `klein-large` | 💰 Paid | ⚡⚡⚡ | ⭐⭐⭐⭐⭐⭐ | ~0.012 pollen/img |
| `gptimage` | 💰 Paid | ⚡⚡ | ⭐⭐⭐⭐⭐ | 2.0-8.0 pollen/M |

## 📖 Commands

### `generate` (or `g`)
Generate an image with your prompt.

```bash
# Full command
./generate.sh generate --prompt "a sunset over mountains" --model flux --width 1024 --height 1024

# Short options
./generate.sh g -p "a sunset" -m zimage -w 512 -h 512

# Even shorter (prompt only)
./generate.sh "a cute cat"
```

**Options:**
- `--prompt, -p` - Image description (required)
- `--model, -m` - Model to use (overrides default)
- `--width, -w` - Image width (default: 1024)
- `--height, -h` - Image height (default: 1024)
- `--seed, -s` - Random seed for reproducibility
- `--filename, -f` - Custom output filename
- `--nologo` - Remove Pollinations watermark
- `--enhance` - Let AI improve your prompt

### `models` (or `m`)
Display all available models with ratings.

```bash
./generate.sh models
```

### `model MODEL_NAME`
Show detailed information about a specific model.

```bash
./generate.sh model klein-large
```

### `set-model MODEL_NAME`
Set your default model for all future generations.

```bash
./generate.sh set-model zimage
```

**Note:** This saves to `.user.conf` and persists across sessions.

### `config`
Display your current configuration.

```bash
./generate.sh config
```

### `help`
Show help message.

```bash
./generate.sh help
```

## ⚙️ Configuration

User preferences are stored in `.user.conf`:

```bash
# Example .user.conf
DEFAULT_IMAGE_MODEL=flux
```

API keys are stored in `.env` (not tracked in git):

```bash
# Example .env
POLLINATIONS_API_KEY=your_key_here
```

## 📁 Structure

```
pollinations-image/
├── generate.sh        # Main entry point
├── lib/
│   └── models.sh      # Model registry and metadata
├── .env               # API keys (private)
├── .user.conf         # User preferences
└── SKILL.md           # This documentation
```

## 🎯 Recommended Workflows

### Draft → Refine → Final

```bash
# 1. Quick draft with fast model
./generate.sh g -p "concept sketch of a dragon" -m zimage -w 512

# 2. Refine with better model
./generate.sh g -p "detailed dragon in a castle" -m flux -w 1024

# 3. Final high-quality render
./generate.sh g -p "masterpiece, highly detailed dragon..." -m klein-large
```

### Daily Driver Setup

```bash
# Set fast model for daily use
./generate.sh set-model zimage

# All future generations use zimage by default
./generate.sh "quick concept"

# Override for special occasion
./generate.sh "important artwork" --model klein-large
```

## 🔑 Getting an API Key

1. Visit [enter.pollinations.ai](https://enter.pollinations.ai)
2. Create an account
3. Request a pollen grant (free tier: 5K images/month)
4. Generate an API key
5. Save it to `.env`: `POLLINATIONS_API_KEY=your_key`

## 🤝 Contributing & Sharing

This skill is designed to be shared! 

### Files to Include

When sharing the skill, include:
- ✅ `generate.sh` — Main script
- ✅ `lib/models.sh` — Model registry
- ✅ `.env.example` — Example API key file
- ✅ `.user.conf.example` — Example user config
- ✅ `SKILL.md` — Documentation

### Files to Exclude (Private)

Do NOT share these (they contain personal data):
- ❌ `.env` — Your private API key
- ❌ `.user.conf` — Your personal preferences
- ❌ `.first-run-complete` — Setup marker

### Adding a New Model

1. Edit `lib/models.sh`
2. Add your model to `MODELS_LIST` following the format:
   ```
   model_id|Display Name|type|cost|speed|quality|Description
   ```
3. Test with `./generate.sh model your_model_id`

### First-Time User Experience

When someone first runs the skill without config files, they'll see a welcome message guiding them through setup. The skill works out-of-the-box with sensible defaults:
- **Default model:** `flux` (free, high quality)
- **API key:** Optional (works with public endpoint)
## 📝 License

MIT - Feel free to use, modify, and share!

---

Made with 🫐 for the OpenClaw community.

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "aprilox",
  "slug": "pollinations-image",
  "displayName": "Pollinations Image Generator",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771677117063,
    "commit": "https://github.com/openclaw/skills/commit/25d3335f517e049700c7ab3e2f6ece4cf4815eea"
  },
  "history": []
}
```

### generate.sh

```shell
#!/bin/sh
# Pollinations Image Generation - Main Script
# Modular, user-friendly image generation with model selection

set -e

# Get script directory
SCRIPT_DIR=$(cd "$(dirname "$0")" && pwd)
LIB_DIR="$SCRIPT_DIR/lib"

# Load model registry
. "$LIB_DIR/models.sh"

# Check for first-time setup
FIRST_RUN=false
if [ ! -f "$SCRIPT_DIR/.env" ] && [ ! -f "$SCRIPT_DIR/.user.conf" ]; then
    FIRST_RUN=true
fi

# Load user config if exists
USER_CONF="$SCRIPT_DIR/.user.conf"
[ -f "$USER_CONF" ] && . "$USER_CONF"

# Welcome message for first-time users
show_welcome() {
    echo ""
    echo "🎉 Welcome to Pollinations Image Generator!"
    echo "═══════════════════════════════════════════════════"
    echo ""
    echo "First time? Here's how to get started:"
    echo ""
    echo "1️⃣  See available models:"
    echo "   ./generate.sh models"
    echo ""
    echo "2️⃣  Set your default model:"
    echo "   ./generate.sh set-model flux"
    echo ""
    echo "3️⃣  Generate your first image:"
    echo "   ./generate.sh 'a cute cat'"
    echo ""
    echo "📖 Full documentation: ./SKILL.md"
    echo ""
    echo "═══════════════════════════════════════════════════"
    echo ""
    # Create a marker file so we don't show this every time
    touch "$SCRIPT_DIR/.first-run-complete"
}

if [ "$FIRST_RUN" = "true" ] && [ ! -f "$SCRIPT_DIR/.first-run-complete" ]; then
    show_welcome
fi

# Load environment
load_env_file() {
    env_path=$1
    [ -f "$env_path" ] || return 0
    while IFS= read -r line || [ -n "$line" ]; do
        case "$line" in ''|\#*) continue ;; esac
        case "$line" in *=*) ;; *) continue ;; esac
        key=${line%%=*}
        value=${line#*=}
        key=$(printf '%s' "$key" | sed 's/^[[:space:]]*//; s/[[:space:]]*$//')
        value=$(printf '%s' "$value" | sed 's/^[[:space:]]*//; s/[[:space:]]*$//')
        case "$value" in
            "*") value=${value#\"}; value=${value%\"} ;;
            '*') value=${value#\'}; value=${value%\'} ;;
        esac
        eval "is_set=\${$key+x}"
        [ -z "$is_set" ] && export "$key=$value"
    done < "$env_path"
}

load_env_file "$SCRIPT_DIR/../.env"
load_env_file "$PWD/.env"

# Config
API_KEY=${POLLINATIONS_API_KEY:-}
BASE_URL="https://gen.pollinations.ai"
OUTPUT_DIR="${OUTPUT_DIR:-$HOME/.openclaw/workspace/outputs/pollinations-image}"

# Helper functions
url_encode() {
    if command -v python3 >/dev/null 2>&1; then
        printf '%s' "$1" | python3 -c "import sys,urllib.parse; print(urllib.parse.quote(sys.stdin.read(), safe=''))"
    else
        printf '%s' "$1" | sed 's/ /%20/g'
    fi
}

slugify() {
    slug=$(printf '%s' "$1" | tr '[:upper:]' '[:lower:]' | sed 's/[^a-z0-9 _-]/ /g; s/[ _-]\+/-/g; s/^-//; s/-$//')
    [ -z "$slug" ] && slug="image"
    printf '%.40s' "$slug"
}

# Commands

print_help() {
    cat <<'EOF'
🎨 Pollinations Image Generator

USAGE:
  generate.sh COMMAND [OPTIONS]

COMMANDS:
  generate, g    Generate an image (default)
  models, m      List all available models
  model NAME     Show details for a specific model
  set-model NAME Set default model for future generations
  config         Show current configuration
  help           Show this help message

GENERATE OPTIONS:
  --prompt TEXT       Image description (required)
  --model MODEL       Override model for this generation
  --width N           Image width (64-2048, default: 1024)
  --height N          Image height (64-2048, default: 1024)
  --seed N            Seed for reproducibility
  --filename NAME     Custom output filename
  --nologo            Remove Pollinations watermark
  --enhance           Let AI improve your prompt

EXAMPLES:
  # List all models
  ./generate.sh models

  # Set default model to zimage (fast)
  ./generate.sh set-model zimage

  # Generate with current default model
  ./generate.sh generate --prompt "a cute cat"
  
  # Quick generation (shortcut)
  ./generate.sh g -p "a cute cat"

  # Use specific model once
  ./generate.sh g -p "artwork" --model klein-large

CONFIGURATION:
  Default model: 
EOF
    echo "    ${DEFAULT_IMAGE_MODEL:-flux}"
    echo ""
    echo "  To change: ./generate.sh set-model MODEL_NAME"
    echo ""
}

cmd_models() {
    print_models_table
}

cmd_model() {
    if [ -z "$1" ]; then
        echo "Usage: $0 model MODEL_NAME"
        echo ""
        echo "Available models:"
        get_model_ids | tr '\n' ' '
        echo ""
        exit 1
    fi
    print_model_details "$1"
}

cmd_set_model() {
    if [ -z "$1" ]; then
        echo "Usage: $0 set-model MODEL_NAME"
        echo ""
        echo "Available models:"
        get_model_ids | tr '\n' ' '
        echo ""
        exit 1
    fi
    
    if ! is_valid_model "$1"; then
        echo "❌ Error: Unknown model '$1'" >&2
        echo "Available models:" >&2
        get_model_ids | tr '\n' ' ' >&2
        echo "" >&2
        exit 1
    fi
    
    # Save to user config
    echo "# User Preferences" > "$USER_CONF"
    echo "DEFAULT_IMAGE_MODEL=$1" >> "$USER_CONF"
    
    model_info=$(get_model_info "$1" display_name)
    type=$(get_model_info "$1" type)
    
    echo "✅ Default model set to: $1 ($model_info)"
    if [ "$type" = "paid" ]; then
        echo "   ⚠️  This is a PAID model (requires pollen credits)"
    else
        echo "   🎁 This is a FREE model"
    fi
}

cmd_config() {
    echo ""
    echo "🔧 Current Configuration"
    echo "═══════════════════════════════════════"
    echo "Default model: ${DEFAULT_IMAGE_MODEL:-flux}"
    echo "Output dir:    $OUTPUT_DIR"
    echo "API Key:       ${API_KEY:+✅ configured}${API_KEY:-❌ not set}"
    echo ""
    echo "📋 Model Details:"
    print_model_details "${DEFAULT_IMAGE_MODEL:-flux}" 2>/dev/null || echo "  (unknown model)"
}

cmd_generate() {
    # Parse arguments
    prompt=""
    model="${DEFAULT_IMAGE_MODEL:-flux}"
    width="1024"
    height="1024"
    seed=""
    filename=""
    nologo="false"
    enhance="false"
    
    while [ $# -gt 0 ]; do
        case "$1" in
            -p|--prompt) shift; prompt=$1 ;;
            -m|--model) shift; model=$1 ;;
            -w|--width) shift; width=$1 ;;
            -h|--height) shift; height=$1 ;;
            -s|--seed) shift; seed=$1 ;;
            -f|--filename) shift; filename=$1 ;;
            --nologo) nologo="true" ;;
            --enhance) enhance="true" ;;
            *) 
                # If no flag and prompt is empty, treat as prompt
                if [ -z "$prompt" ] && [ "${1#-}" = "$1" ]; then
                    prompt=$1
                fi
                ;;
        esac
        shift
    done
    
    # Validate
    if [ -z "$prompt" ]; then
        echo "❌ Error: Prompt is required." >&2
        echo "Usage: $0 generate --prompt 'your description'" >&2
        exit 1
    fi
    
    if ! is_valid_model "$model"; then
        echo "❌ Error: Unknown model '$model'" >&2
        echo "Run '$0 models' to see available models." >&2
        exit 1
    fi
    
    # Validate dimensions
    if [ "$width" -gt 2048 ] || [ "$height" -gt 2048 ]; then
        echo "❌ Error: Max dimension is 2048x2048" >&2
        exit 1
    fi
    if [ "$width" -lt 64 ] || [ "$height" -lt 64 ]; then
        echo "❌ Error: Min dimension is 64x64" >&2
        exit 1
    fi
    
    # Generate filename
    if [ -z "$filename" ]; then
        timestamp=$(date +"%Y-%m-%d-%H-%M-%S")
        slug=$(slugify "$prompt")
        filename="${timestamp}-${slug}.png"
    fi
    
    # Setup output
    mkdir -p "$OUTPUT_DIR"
    output_path="$OUTPUT_DIR/$(basename "$filename")"
    
    # Build URL
    encoded_prompt=$(url_encode "$prompt")
    api_url="${BASE_URL}/image/${encoded_prompt}?width=${width}&height=${height}&model=${model}"
    [ -n "$seed" ] && api_url="${api_url}&seed=${seed}"
    [ "$nologo" = "true" ] && api_url="${api_url}&nologo=true"
    [ "$enhance" = "true" ] && api_url="${api_url}&enhance=true"
    
    # Get model info for display
    model_name=$(get_model_info "$model" display_name)
    model_type=$(get_model_info "$model" type)
    
    echo ""
    echo "🎨 Generating Image"
    echo "═══════════════════════════════════════"
    printf "  Model:  %s (%s)\n" "$model_name" "$model"
    printf "  Type:   %s\n" "$([ "$model_type" = "free" ] && echo "🎁 FREE" || echo "💰 PAID")"
    printf "  Size:   %sx%s\n" "$width" "$height"
    printf "  Prompt: %s\n" "$prompt"
    echo ""
    
    # Download
    curl_cmd="curl -sS -L -o \"$output_path\" --max-time 120"
    [ -n "$API_KEY" ] && curl_cmd="$curl_cmd -H \"Authorization: Bearer $API_KEY\""
    curl_cmd="$curl_cmd \"$api_url\""
    
    if ! eval "$curl_cmd"; then
        echo "❌ Error: Failed to generate image" >&2
        exit 1
    fi
    
    # Verify
    if ! file "$output_path" | grep -qE "PNG|JPEG|JPG|image data"; then
        echo "❌ Error: Invalid image received" >&2
        cat "$output_path" 2>/dev/null | head -c 500 >&2
        rm -f "$output_path"
        exit 1
    fi
    
    file_size=$(stat -c%s "$output_path" 2>/dev/null || stat -f%z "$output_path" 2>/dev/null || echo "?")
    
    echo "✅ Image generated successfully!"
    echo ""
    echo "📁 File: $(basename "$output_path")"
    echo "📊 Size: ${file_size} bytes"
    echo "📂 Path: $(realpath "$output_path")"
    echo ""
}

# Main entry point

COMMAND=${1:-generate}
shift || true

case "$COMMAND" in
    generate|g)
        cmd_generate "$@"
        ;;
    models|m|list)
        cmd_models
        ;;
    model)
        cmd_model "$@"
        ;;
    set-model|set)
        cmd_set_model "$@"
        ;;
    config|cfg)
        cmd_config
        ;;
    help|--help|-h)
        print_help
        ;;
    *)
        # If first arg doesn't look like a command, treat as generate with prompt
        if [ -n "$COMMAND" ] && [ "${COMMAND#-}" = "$COMMAND" ]; then
            cmd_generate --prompt "$COMMAND" "$@"
        else
            echo "Unknown command: $COMMAND" >&2
            echo "Run '$0 help' for usage." >&2
            exit 1
        fi
        ;;
esac
```

### models.sh

```shell
#!/bin/sh
# Pollinations Image Models Registry
# This file defines all available models with their metadata

# Format: model_id|display_name|type|cost|speed|quality|description

MODELS_LIST="flux|Flux Schnell|free|0.0002|medium|5|Fast high-quality generation - best default
zimage|Z-Image Turbo|free|0.0002|fast|4|Ultra fast for quick drafts
klein|FLUX.2 Klein 4B|paid|0.008|medium|5|Premium quality with more details
klein-large|FLUX.2 Klein 9B|paid|0.012|slow|6|Maximum quality, slower generation
gptimage|GPT Image 1 Mini|paid|2.0|medium|5|DALL-E style generation"

# Get all model IDs
get_model_ids() {
    echo "$MODELS_LIST" | cut -d'|' -f1
}

# Get model info by ID
# Usage: get_model_info flux display_name
get_model_info() {
    model_id="$1"
    field="$2"
    
    case "$field" in
        id) col=1 ;;
        display_name) col=2 ;;
        type) col=3 ;;
        cost) col=4 ;;
        speed) col=5 ;;
        quality) col=6 ;;
        description) col=7 ;;
        *) echo ""; return ;;
    esac
    
    echo "$MODELS_LIST" | grep "^$model_id|" | cut -d'|' -f"$col"
}

# Check if model is valid
is_valid_model() {
    model_id="$1"
    echo "$MODELS_LIST" | grep -q "^$model_id|"
}

# Get models by type (free/paid)
get_models_by_type() {
    model_type="$1"
    echo "$MODELS_LIST" | grep "|$model_type|" | cut -d'|' -f1
}

# Format model for display
format_model_line() {
    model_id="$1"
    display_name=$(get_model_info "$model_id" display_name)
    type=$(get_model_info "$model_id" type)
    cost=$(get_model_info "$model_id" cost)
    speed=$(get_model_info "$model_id" speed)
    quality=$(get_model_info "$model_id" quality)
    
    # Stars for quality
    stars=""
    i=0
    while [ $i -lt "$quality" ]; do
        stars="${stars}⭐"
        i=$((i + 1))
    done
    
    # Speed indicator
    speed_icon=""
    case "$speed" in
        fast) speed_icon="⚡" ;;
        medium) speed_icon="⚡⚡" ;;
        slow) speed_icon="⚡⚡⚡" ;;
    esac
    
    # Type indicator
    type_indicator=""
    if [ "$type" = "free" ]; then
        type_indicator="🎁 FREE"
    else
        type_indicator="💰 PAID"
    fi
    
    printf "  %-12s %-22s %s %s %s\n" "$model_id" "$display_name" "$stars" "$speed_icon" "$type_indicator"
}

# Print all models in a nice table
print_models_table() {
    echo ""
    echo "╔══════════════════════════════════════════════════════════════════╗"
    echo "║           POLLINATIONS IMAGE MODELS                              ║"
    echo "╠══════════════════════════════════════════════════════════════════╣"
    echo "║  ID          NAME                   QUALITY   SPEED    TYPE      ║"
    echo "╠══════════════════════════════════════════════════════════════════╣"
    
    # Free models first
    echo "║  🎁 FREE MODELS (5K images/month):                              ║"
    for model in $(get_models_by_type free); do
        line=$(format_model_line "$model")
        printf "║%-66s║\n" "$line"
    done
    
    echo "║                                                                  ║"
    echo "║  💰 PAID MODELS (requires pollen credits):                      ║"
    for model in $(get_models_by_type paid); do
        line=$(format_model_line "$model")
        printf "║%-66s║\n" "$line"
    done
    
    echo "╚══════════════════════════════════════════════════════════════════╝"
    echo ""
    echo "Usage: generate_image.sh --model MODEL_NAME"
    echo "Get pollen: https://enter.pollinations.ai"
    echo ""
}

# Print single model details
print_model_details() {
    model_id="$1"
    
    if ! is_valid_model "$model_id"; then
        echo "Error: Unknown model '$model_id'" >&2
        return 1
    fi
    
    display_name=$(get_model_info "$model_id" display_name)
    type=$(get_model_info "$model_id" type)
    cost=$(get_model_info "$model_id" cost)
    speed=$(get_model_info "$model_id" speed)
    quality=$(get_model_info "$model_id" quality)
    description=$(get_model_info "$model_id" description)
    
    echo ""
    echo "╔══════════════════════════════════════════════════════════════╗"
    echo "║  MODEL: $display_name"
    echo "╠══════════════════════════════════════════════════════════════╣"
    echo "║  ID:        $model_id"
    echo "║  Type:      $type"
    echo "║  Cost:      ~$cost pollen/img"
    echo "║  Speed:     $speed"
    echo "║  Quality:   $quality/6"
    echo "║"
    echo "║  Description:"
    echo "║  $description"
    echo "╚══════════════════════════════════════════════════════════════╝"
    echo ""
}
```

