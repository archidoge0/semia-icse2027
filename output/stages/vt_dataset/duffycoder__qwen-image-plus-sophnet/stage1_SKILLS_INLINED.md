---
name: qwen-image-plus-sophnet
description: Generate images via Sophnet Qwen-Image-Plus and poll for task completion. Use when the user asks for Sophnet image generation, Qwen-Image-Plus, or requests an image from the Sophnet API.
---

# Qwen-Image-Plus (Sophnet) Image Generation

Use the Sophnet image generator API to create an image task, poll until it
finishes, then return the image URL.

## Quick Start

Set the API key (preferred):
```bash
export SOPHNET_API_KEY="YOUR_API_KEY"
```

Run the script with an absolute path (do NOT cd to the skill directory):
```bash
bash /home/shutongshan/.openclaw/workspace/skills/qwen-image-plus-sophnet/scripts/generate_image.sh --prompt "your prompt"
```

## Script Options

- `--prompt` (required): user prompt
- `--negative-prompt` (optional)
- `--size` (optional, default `1024*1024`)
- `--n` (optional, default `1`)
- `--watermark` (optional, default `false`)
- `--prompt-extend` (optional, default `true`)
- `--api-key` (optional, overrides `SOPHNET_API_KEY`)
- `--poll-interval` (optional, default `2`)
- `--max-wait` (optional, default `300`)

## Output Contract

The script prints:
- `TASK_ID=...`
- `STATUS=succeeded`
- `IMAGE_URL=...` (one or more lines)

Use the `IMAGE_URL` value to respond to the user.

## Workflow

1. POST create-task with `model=Qwen-Image-Plus` and user prompt
2. Poll GET task status until `SUCCEEDED`
3. Extract `url` and return to the user

## Real Example (captured run)

Prompt:
```text
A scenic mountain landscape in ink wash style
```

Command:
```bash
bash /home/shutongshan/.openclaw/workspace/skills/qwen-image-plus-sophnet/scripts/generate_image.sh \
  --prompt "A scenic mountain landscape in ink wash style" \
  --negative-prompt "blurry, low quality" \
  --size "1024*1024" \
  --n 1 \
  --watermark false \
  --prompt-extend true
```

Output:
```text
TASK_ID=7BWFICt0zgLvuaTKg8ZoDg
STATUS=succeeded
IMAGE_URL=https://dashscope-result-wlcb-acdr-1.oss-cn-wulanchabu-acdr-1.aliyuncs.com/7d/d5/20260203/cfc32567/f0e3ac18-31f6-4a1a-b680-a71d3e6bcbe03032414431.png?Expires=1770714400&OSSAccessKeyId=LTAI5tKPD3TMqf2Lna1fASuh&Signature=fF12GZ7RgGsC7OpEkGCapkBUXws%3D
```

## Common Errors

- `Error: No API key provided.` -> set `SOPHNET_API_KEY` or pass `--api-key`
- `STATUS=failed` -> check key permissions/quota or prompt parameters
- `Error: url not found in response` -> inspect API response manually

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "duffycoder",
  "slug": "qwen-image-plus-sophnet",
  "displayName": "Qwen Image Plus Sophnet",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770109527834,
    "commit": "https://github.com/clawdbot/skills/commit/9c40014e12c7518f22a9a9013d5b09129393c3dd"
  },
  "history": []
}
```

### scripts/generate_image.sh

```shell
#!/usr/bin/env bash
set -euo pipefail

usage() {
  cat <<'USAGE'
Usage:
  bash generate_image.sh --prompt "text" [options]

Options:
  --prompt "text"             Required. Image prompt.
  --negative-prompt "text"    Optional. Negative prompt.
  --size "1024*1024"          Optional. Default: 1024*1024
  --n 1                       Optional. Default: 1
  --watermark true|false      Optional. Default: false
  --prompt-extend true|false  Optional. Default: true
  --api-key "KEY"             Optional. If not set, uses SOPHNET_API_KEY.
  --poll-interval 2           Optional. Seconds between polls. Default: 2
  --max-wait 300              Optional. Max seconds to wait. Default: 300
USAGE
}

json_escape() {
  printf '%s' "$1" | sed -e 's/\\/\\\\/g' -e 's/"/\\"/g' -e 's/\r/\\r/g' -e 's/\t/\\t/g' -e 's/\n/\\n/g'
}

to_bool() {
  local val
  val="$(printf '%s' "$1" | tr '[:upper:]' '[:lower:]')"
  case "$val" in
    true|1|yes|y)
      printf 'true'
      ;;
    false|0|no|n)
      printf 'false'
      ;;
    *)
      return 1
      ;;
  esac
}

extract_first_by_keys() {
  local resp="$1"
  shift
  local key val
  for key in "$@"; do
    val="$(printf '%s' "$resp" | awk -v key="$key" '
      match($0, "\""key"\"[[:space:]]*:[[:space:]]*\"([^\"]*)\"", m) { print m[1]; exit }
    ')"
    if [[ -n "$val" ]]; then
      printf '%s' "$val"
      return 0
    fi
  done
  return 1
}

extract_all_urls() {
  printf '%s' "$1" | awk '
    {
      s = $0
      while (match(s, /"url"[[:space:]]*:[[:space:]]*"[^"]*"/)) {
        seg = substr(s, RSTART, RLENGTH)
        sub(/^"url"[[:space:]]*:[[:space:]]*"/, "", seg)
        sub(/"$/, "", seg)
        print seg
        s = substr(s, RSTART + RLENGTH)
      }
    }
  '
}

PROMPT=""
NEGATIVE_PROMPT=""
SIZE="1024*1024"
N="1"
WATERMARK="false"
PROMPT_EXTEND="true"
API_KEY=""
POLL_INTERVAL="2"
MAX_WAIT="300"

while [[ $# -gt 0 ]]; do
  case "$1" in
    --prompt)
      PROMPT="$2"
      shift 2
      ;;
    --negative-prompt)
      NEGATIVE_PROMPT="$2"
      shift 2
      ;;
    --size)
      SIZE="$2"
      shift 2
      ;;
    --n)
      N="$2"
      shift 2
      ;;
    --watermark)
      WATERMARK="$2"
      shift 2
      ;;
    --prompt-extend)
      PROMPT_EXTEND="$2"
      shift 2
      ;;
    --api-key)
      API_KEY="$2"
      shift 2
      ;;
    --poll-interval)
      POLL_INTERVAL="$2"
      shift 2
      ;;
    --max-wait)
      MAX_WAIT="$2"
      shift 2
      ;;
    -h|--help)
      usage
      exit 0
      ;;
    *)
      echo "Unknown argument: $1" >&2
      usage
      exit 1
      ;;
  esac
done

if [[ -z "$PROMPT" ]]; then
  echo "Error: --prompt is required." >&2
  exit 1
fi

if [[ -z "$API_KEY" ]]; then
  API_KEY="${SOPHNET_API_KEY:-}"
fi

if [[ -z "$API_KEY" ]]; then
  echo "Error: No API key provided. Set SOPHNET_API_KEY or use --api-key." >&2
  exit 1
fi

if ! command -v curl >/dev/null 2>&1; then
  echo "Error: curl not found." >&2
  exit 1
fi

prompt_esc="$(json_escape "$PROMPT")"
payload_input="\"prompt\":\"${prompt_esc}\""

if [[ -n "$NEGATIVE_PROMPT" ]]; then
  neg_esc="$(json_escape "$NEGATIVE_PROMPT")"
  payload_input="${payload_input},\"negative_prompt\":\"${neg_esc}\""
fi

params=""
if [[ -n "$SIZE" ]]; then
  size_esc="$(json_escape "$SIZE")"
  params="\"size\":\"${size_esc}\""
fi

if [[ -n "$N" ]]; then
  case "$N" in
    ''|*[!0-9]*)
      echo "Error: invalid --n (must be integer)." >&2
      exit 1
      ;;
  esac
  if [[ -n "$params" ]]; then params="${params},"; fi
  params="${params}\"n\":${N}"
fi

if [[ -n "$WATERMARK" ]]; then
  wm_bool="$(to_bool "$WATERMARK" || true)"
  if [[ -z "$wm_bool" ]]; then
    echo "Error: invalid --watermark (true/false)." >&2
    exit 1
  fi
  if [[ -n "$params" ]]; then params="${params},"; fi
  params="${params}\"watermark\":${wm_bool}"
fi

if [[ -n "$PROMPT_EXTEND" ]]; then
  pe_bool="$(to_bool "$PROMPT_EXTEND" || true)"
  if [[ -z "$pe_bool" ]]; then
    echo "Error: invalid --prompt-extend (true/false)." >&2
    exit 1
  fi
  if [[ -n "$params" ]]; then params="${params},"; fi
  params="${params}\"prompt_extend\":${pe_bool}"
fi

payload="{\"model\":\"Qwen-Image-Plus\",\"input\":{${payload_input}}"
if [[ -n "$params" ]]; then
  payload="${payload},\"parameters\":{${params}}"
fi
payload="${payload}}"

create_resp="$(curl -sS -X POST "https://www.sophnet.com/api/open-apis/projects/easyllms/imagegenerator/task" \
  -H "Authorization: Bearer ${API_KEY}" \
  -H "Content-Type: application/json" \
  -d "${payload}"
)"

if [[ -z "$create_resp" ]]; then
  echo "Error: empty response from create task API." >&2
  exit 1
fi

task_id="$(extract_first_by_keys "$create_resp" "task_id" "taskId" "taskID" "id" || true)"
if [[ -z "$task_id" ]]; then
  echo "Error: task_id not found in response." >&2
  echo "$create_resp" >&2
  exit 1
fi

echo "TASK_ID=${task_id}"

start_ts="$(date +%s)"
final_resp=""

while true; do
  now_ts="$(date +%s)"
  elapsed="$((now_ts - start_ts))"
  if (( elapsed > MAX_WAIT )); then
    echo "Error: timed out after ${MAX_WAIT}s." >&2
    exit 1
  fi

  status_resp="$(curl -sS -X GET "https://www.sophnet.com/api/open-apis/projects/easyllms/imagegenerator/task/${task_id}" \
    -H "Authorization: Bearer ${API_KEY}"
  )"

  status="$(extract_first_by_keys "$status_resp" "status" "taskStatus" "task_status" || true)"

  status_norm="$(printf "%s" "$status" | tr '[:upper:]' '[:lower:]')"
  if [[ "$status_norm" == "succeeded" || "$status_norm" == "success" ]]; then
    final_resp="$status_resp"
    echo "STATUS=succeeded"
    break
  fi
  if [[ "$status_norm" == "failed" || "$status_norm" == "error" ]]; then
    echo "STATUS=failed" >&2
    echo "$status_resp" >&2
    exit 1
  fi

  sleep "$POLL_INTERVAL"
done

urls="$(extract_all_urls "$final_resp" || true)"
if [[ -z "$urls" ]]; then
  echo "Error: url not found in response." >&2
  echo "$final_resp" >&2
  exit 1
fi
while IFS= read -r u; do
  [[ -n "$u" ]] && echo "IMAGE_URL=${u}"
done <<<"$urls"
```

