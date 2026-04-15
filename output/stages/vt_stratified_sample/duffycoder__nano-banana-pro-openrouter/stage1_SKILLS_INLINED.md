---
name: nano-banana-pro-openrouter
description: Generate images with Nano Banana Pro via OpenRouter. Use when the user asks for image generation, mentions Nano Banana Pro, Gemini 3 Pro Image, or OpenRouter image generation.
---

# Nano Banana Pro Image Generation

Generate new images using OpenRouter's Nano Banana Pro (Gemini 3 Pro Image Preview).

## Usage

Run the script using an absolute path (do NOT cd to the skill directory first):

Generate new image:
```bash
sh ~/.openclaw/workspace/skills/nano-banana-pro-openrouter/scripts/generate_image.sh --prompt "your image description" [--filename "output-name.png" | --filename auto] [--resolution 1K|2K|4K] [--api-key KEY]
```
Note: the shell version currently supports generation only (no input image editing).

Important:
- Images are always saved under `~/.openclaw/workspace/outputs/nano-banana-pro-openrouter`
- If `--filename` contains a path, only the basename is used

## Default Workflow (draft -> iterate -> final)

Goal: fast iteration without burning time on 4K until the prompt is correct.

- Draft (1K): quick feedback loop
  - `sh ~/.openclaw/workspace/skills/nano-banana-pro-openrouter/scripts/generate_image.sh --prompt "<draft prompt>" --filename auto --resolution 1K`
- Iterate: adjust prompt in small diffs; keep filename new per run
- Final (4K): only when prompt is locked
  - `sh ~/.openclaw/workspace/skills/nano-banana-pro-openrouter/scripts/generate_image.sh --prompt "<final prompt>" --filename auto --resolution 4K`

## Resolution Options

The Gemini 3 Pro Image API supports three resolutions (uppercase K required):

- 1K (default) - ~1024px resolution
- 2K - ~2048px resolution
- 4K - ~4096px resolution

Map user requests to API parameters:
- No mention of resolution -> 1K
- "low resolution", "1080", "1080p", "1K" -> 1K
- "2K", "2048", "normal", "medium resolution" -> 2K
- "high resolution", "high-res", "hi-res", "4K", "ultra" -> 4K

## API Key and Base URL

The script checks for the API key in this order:
1. --api-key argument (use if user provided a key in chat)
2. OPENROUTER_API_KEY environment variable

The API base URL must be set via OPENROUTER_BASE_URL. Use the full chat
completions endpoint (for OpenRouter: `https://openrouter.ai/api/v1/chat/completions`).

The script also loads .env files automatically (if present):
- Current working directory .env
- Skill directory .env

Important: If a .env file exists, do not ask the user for the key up front.
Just run the script and only ask if it errors with "No API key provided."

### OpenClaw Chat Execution Rules

- OpenClaw does NOT auto-source the skill .env file
- If `~/.openclaw/workspace/skills/nano-banana-pro-openrouter/.env` exists:
  1. Use the `read` tool to read `.env`
  2. Extract `OPENROUTER_API_KEY` and `OPENROUTER_BASE_URL`
  3. Always pass the key via `--api-key` when running the script
- Only ask the user if .env is missing or the key cannot be read
- If the user asks for a timestamped filename, prefer `--filename auto` (do not handwrite dates)

If neither is available, the script exits with an error message.

## Preflight and Common Failures (fast fixes)

Preflight:
- `command -v sh` (must exist)
- `command -v curl` (must exist)
- `command -v base64` (must exist)

Common failures:
- `Error: No API key provided.` -> read .env and retry with --api-key; if still failing, ask the user to set OPENROUTER_API_KEY
- `Error: No API base URL provided.` -> ensure OPENROUTER_BASE_URL is set to a full chat completions endpoint
- `Error loading input image:` -> wrong path or unreadable file; verify --input-image points to a real image
- "quota/permission/403" style API errors -> wrong key, no access, or quota exceeded; try a different key/account

## Filename Generation

Generate filenames with the pattern: `yyyy-mm-dd-hh-mm-ss-name.png`

Format: `{timestamp}-{descriptive-name}.png`
- Timestamp: Current date/time in format `yyyy-mm-dd-hh-mm-ss` (24-hour format)
- Name: Descriptive lowercase text with hyphens
- Keep the descriptive part concise (1-5 words typically)
- Use context from the user's prompt or conversation
- If unclear, use `image`

Examples:
- Prompt "A serene Japanese garden" -> `2025-11-23-14-23-05-japanese-garden.png`
- Prompt "sunset over mountains" -> `2025-11-23-15-30-12-sunset-mountains.png`
- Prompt "create an image of a robot" -> `2025-11-23-16-45-33-robot.png`
- Unclear context -> `2025-11-23-17-12-48-image.png`

Tip: To avoid incorrect timestamps, pass `--filename auto` and let the script
generate the filename using the system clock.

## Image Editing (Not Supported in Shell Version)

The shell script only supports generating new images. Editing an input image is not available in this version.

## Prompt Handling

For generation: pass the user's image description as-is to --prompt. Only rework if clearly insufficient.

## Prompt Templates (high hit-rate)

Use templates when the user is vague or when edits must be precise.

Generation template:
- "Create an image of: <subject>. Style: <style>. Composition: <camera/shot>. Lighting: <lighting>. Background: <background>. Color palette: <palette>. Avoid: <list>."

## Output

- Saves PNG to `~/.openclaw/workspace/outputs/nano-banana-pro-openrouter`
- If `--filename` includes a path, only the basename is used
- Script outputs the full path to the generated image
- Script also outputs `MEDIA_URL=file:///absolute/path` for each image

### Show the image in the reply

- Use the MEDIA_URL value to attach the image in the model response
- In OpenClaw, prefer sending a message with mediaUrl set to that file:// URL
- Also include the file path in text for reference

## Examples

Generate new image:
```bash
sh ~/.openclaw/workspace/skills/nano-banana-pro-openrouter/scripts/generate_image.sh --prompt "A serene Japanese garden with cherry blossoms" --filename auto --resolution 4K
```

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "duffycoder",
  "slug": "nano-banana-pro-openrouter",
  "displayName": "Nano Banana Pro OpenRouter",
  "latest": {
    "version": "1.0.1",
    "publishedAt": 1770104417525,
    "commit": "https://github.com/clawdbot/skills/commit/1718450f886a4b9a5d4a201646095d72f16a70d1"
  },
  "history": [
    {
      "version": "1.0.0",
      "publishedAt": 1770032132075,
      "commit": "https://github.com/clawdbot/skills/commit/006f7bb1fd9fa1f5718932c8e8b12a3e6a9f9dba"
    }
  ]
}
```

### scripts/generate_image.sh

```shell
#!/bin/sh
set -e

usage() {
  cat <<'EOF'
Generate images using OpenRouter Nano Banana Pro (Gemini 3 Pro Image Preview).

Usage:
  sh /abs/path/generate_image.sh --prompt "your image description" \
    [--filename "output-name.png" | --filename auto] \
    [--resolution 1K|2K|4K] \
    [--api-key KEY]

Notes:
  - This script generates new images only (no input image editing).
  - Images are saved under ~/.openclaw/workspace/outputs/nano-banana-pro-openrouter
EOF
}

json_escape() {
  # Escape backslash, double quotes, and control characters for JSON strings
  printf '%s' "$1" \
    | sed -e 's/\\/\\\\/g' \
          -e 's/"/\\"/g' \
          -e ':a;N;$!ba;s/\n/\\n/g' \
          -e 's/\r/\\r/g' \
          -e 's/\t/\\t/g'
}

slugify() {
  slug=$(printf '%s' "$1" \
    | tr '[:upper:]' '[:lower:]' \
    | sed 's/[^a-z0-9 _-]/ /g; s/[ _-]\+/-/g; s/^-//; s/-$//')
  if [ -z "$slug" ]; then
    slug="image"
  fi
  printf '%.40s' "$slug"
}

load_env_file() {
  env_path=$1
  [ -f "$env_path" ] || return 0
  while IFS= read -r line || [ -n "$line" ]; do
    case "$line" in
      ''|\#*) continue ;;
    esac
    case "$line" in
      *=*) ;;
      *) continue ;;
    esac
    key=${line%%=*}
    value=${line#*=}
    key=$(printf '%s' "$key" | sed 's/^[[:space:]]*//; s/[[:space:]]*$//')
    value=$(printf '%s' "$value" | sed 's/^[[:space:]]*//; s/[[:space:]]*$//')
    case "$key" in
      ''|*[!A-Za-z0-9_]*|[0-9]*)
        continue
        ;;
    esac
    case "$value" in
      \"*\") value=${value#\"}; value=${value%\"} ;;
      \'*\') value=${value#\'}; value=${value%\'} ;;
    esac
    eval "is_set=\${$key+x}"
    if [ -z "$is_set" ]; then
      export "$key=$value"
    fi
  done < "$env_path"
}

extract_image_urls() {
  awk '{
    s=$0
    while (match(s, /"image_url"[[:space:]]*:[[:space:]]*{[^}]*"url"[[:space:]]*:[[:space:]]*"([^"]+)"/, m)) {
      print m[1]
      s=substr(s, RSTART+RLENGTH)
    }
    while (match(s, /"imageUrl"[[:space:]]*:[[:space:]]*{[^}]*"url"[[:space:]]*:[[:space:]]*"([^"]+)"/, m)) {
      print m[1]
      s=substr(s, RSTART+RLENGTH)
    }
  }'
}

prompt=""
filename=""
resolution="1K"
api_key=""

while [ $# -gt 0 ]; do
  case "$1" in
    -p|--prompt)
      shift
      prompt=$1
      ;;
    -f|--filename)
      shift
      filename=$1
      ;;
    -r|--resolution)
      shift
      resolution=$1
      ;;
    -k|--api-key)
      shift
      api_key=$1
      ;;
    -h|--help)
      usage
      exit 0
      ;;
    --)
      shift
      break
      ;;
    *)
      echo "Error: Unknown argument: $1" >&2
      usage >&2
      exit 1
      ;;
  esac
  shift
done

if [ -z "$prompt" ]; then
  echo "Error: --prompt is required." >&2
  usage >&2
  exit 1
fi

case "$resolution" in
  1K|2K|4K) ;;
  *)
    echo "Error: Invalid resolution '$resolution' (use 1K|2K|4K)." >&2
    exit 1
    ;;
esac

script_dir=$(cd "$(dirname "$0")" && pwd)
skill_dir=$(cd "$script_dir/.." && pwd)

load_env_file "$PWD/.env"
load_env_file "$skill_dir/.env"

if [ -z "$api_key" ]; then
  api_key=${OPENROUTER_API_KEY:-}
fi

if [ -z "$api_key" ]; then
  echo "Error: No API key provided." >&2
  echo "Please either:" >&2
  echo "  1. Provide --api-key argument" >&2
  echo "  2. Set OPENROUTER_API_KEY environment variable" >&2
  exit 1
fi

base_url=${OPENROUTER_BASE_URL:-}
if [ -z "$base_url" ]; then
  echo "Error: No API base URL provided." >&2
  echo "Please set OPENROUTER_BASE_URL environment variable" >&2
  exit 1
fi

if [ -z "$filename" ] || [ "$filename" = "auto" ] || [ "$filename" = "timestamp" ] || [ "$filename" = "now" ]; then
  timestamp=$(date +"%Y-%m-%d-%H-%M-%S")
  slug=$(slugify "$prompt")
  filename="${timestamp}-${slug}.png"
  printf 'Auto filename: %s\n' "$filename"
fi

output_base_dir="$HOME/.openclaw/workspace/outputs/nano-banana-pro-openrouter"
mkdir -p "$output_base_dir"
output_name=$(basename "$filename")
output_path="$output_base_dir/$output_name"

escaped_prompt=$(json_escape "$prompt")

payload=$(cat <<EOF
{
  "model": "google/gemini-3-pro-image-preview",
  "messages": [
    {
      "role": "user",
      "content": "$escaped_prompt"
    }
  ],
  "modalities": ["image", "text"],
  "image_config": {"image_size": "$resolution"},
  "stream": false
}
EOF
)

response_file=$(mktemp)
trap 'rm -f "$response_file"' EXIT

if ! http_code=$(curl -sS -o "$response_file" -w "%{http_code}" \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer $api_key" \
  -d "$payload" \
  "$base_url"); then
  echo "Error: Request failed." >&2
  exit 1
fi

case "$http_code" in
  2??) ;;
  *)
    echo "Error: API returned HTTP $http_code" >&2
    cat "$response_file" >&2
    exit 1
    ;;
esac

response_one_line=$(tr -d '\n' < "$response_file")

error_message=$(printf '%s' "$response_one_line" \
  | sed -n 's/.*"error"[^{]*{[^}]*"message"[[:space:]]*:[[:space:]]*"\([^"]*\)".*/\1/p')
if [ -n "$error_message" ]; then
  echo "Error: $error_message" >&2
  exit 1
fi

urls=$(printf '%s' "$response_one_line" | extract_image_urls)
if [ -z "$urls" ]; then
  echo "Error: No image URLs found in response." >&2
  exit 1
fi

index=1
printf '%s\n' "$urls" | while IFS= read -r raw_url; do
  [ -z "$raw_url" ] && continue
  url=$(printf '%s' "$raw_url" | sed 's#\\/#/#g; s#\\\\#\\#g; s#\\"#"#g')
  if [ "$index" -eq 1 ]; then
    target_path="$output_path"
  else
    base="${output_path%.*}"
    ext="${output_path##*.}"
    if [ "$base" = "$output_path" ]; then
      target_path="${output_path}-$index"
    else
      target_path="${base}-$index.${ext}"
    fi
  fi

  case "$url" in
    data:*base64,*)
      data="${url#*,}"
      printf '%s' "$data" | base64 -d > "$target_path"
      ;;
    data:*)
      data="${url#*,}"
      printf '%b' "$(printf '%s' "$data" | sed 's/%/\\x/g')" > "$target_path"
      ;;
    *)
      curl -sS -o "$target_path" "$url"
      ;;
  esac

  printf '\nImage saved: %s\nMEDIA_URL=file://%s\n' "$target_path" "$target_path"
  index=$((index + 1))
done
```

