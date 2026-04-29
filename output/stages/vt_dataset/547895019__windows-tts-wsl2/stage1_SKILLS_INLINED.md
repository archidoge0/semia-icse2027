---
name: windows-tts
description: 在 Windows 11 上"直接发声"的 TTS（从 WSL2/TUI 调用 powershell.exe + System.Speech）。适用于用户说"说出来/读出来/语音播报/用TTS"，或反馈"没声音/tts 生成的 mp3 是空的/播不出来"，以及需要中文语音但 OpenClaw 内置 tts 不可用时。
---

# Windows TTS (WSL2)

Use Windows built-in TTS via `powershell.exe` so audio plays through the **Windows 默认输出设备**（无需 WSLg/PulseAudio）。

## 什么时候用这个 skill（触发提示）

当用户出现以下表达时，优先用本 skill，而不是 OpenClaw 内置 `tts`（后者可能生成空 mp3 或在某些环境无声）：
- "说出来 / 读出来 / 念一下 / 语音播报 / 用 TTS"
- "还没声音 / 没声音 / 播不出来"
- "中文语音"且希望**直接从电脑扬声器播放**

> 注意：本 skill 是"直接播放"，不会返回音频文件路径。

## Quick start（直接说出来）

Run from WSL:

```bash
bash {baseDir}/scripts/say.sh "你好，我是你的助手。"
```

## List installed voices

```bash
bash {baseDir}/scripts/list_voices.sh
```

## Speak with a specific voice

```bash
bash {baseDir}/scripts/say.sh --voice "VOICE_NAME" "你好，我以后会用这个声音说话。"
```

## Notes

- If you embed PowerShell directly in bash, remember: **escape `$`** or use outer single quotes; otherwise bash expands `$s` and breaks the command.
- If the user reports errors like `=New-Object` or `TypeName:` prompts, prefer the provided scripts instead of ad-hoc quoting.

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "547895019",
  "slug": "windows-tts-wsl2",
  "displayName": "Windows TTS (WSL2)",
  "latest": {
    "version": "1.1.1",
    "publishedAt": 1771153181427,
    "commit": "https://github.com/openclaw/skills/commit/fdd88f034397b0ddcb3db2cefb393d8bfa48fb90"
  },
  "history": [
    {
      "version": "1.0.0",
      "publishedAt": 1771075767707,
      "commit": "https://github.com/openclaw/skills/commit/6a706ee984faf31f6310918fab301ace4b8af0c0"
    }
  ]
}
```

### scripts/list_voices.sh

```shell
#!/usr/bin/env bash
set -euo pipefail

# List installed voices on Windows (from WSL).
# Note: Escape $ to prevent bash expansion.
powershell.exe -NoProfile -Command "Add-Type -AssemblyName System.Speech; \$s=[System.Speech.Synthesis.SpeechSynthesizer]::new(); \$s.GetInstalledVoices() | ForEach-Object { \$_.VoiceInfo.Name }"
```

### scripts/say.sh

```shell
#!/usr/bin/env bash
set -euo pipefail

VOICE=""
RATE=""
VOLUME=""

usage() {
  cat <<'EOF'
Usage:
  say.sh [--voice "VOICE_NAME"] [--rate -10..10] [--volume 0..100] "TEXT..."

Examples:
  say.sh "你好，我是你的助手。"
  say.sh --voice "Microsoft Xiaoxiao - Chinese (Simplified, PRC)" "你好"
EOF
}

# Parse flags
while [[ $# -gt 0 ]]; do
  case "$1" in
    -h|--help)
      usage; exit 0 ;;
    --voice)
      VOICE=${2:-}; shift 2 ;;
    --rate)
      RATE=${2:-}; shift 2 ;;
    --volume)
      VOLUME=${2:-}; shift 2 ;;
    --)
      shift; break ;;
    *)
      break ;;
  esac
done

if [[ $# -lt 1 ]]; then
  usage >&2
  exit 1
fi

TEXT="$*"

PS="Add-Type -AssemblyName System.Speech; \$s=[System.Speech.Synthesis.SpeechSynthesizer]::new();"

if [[ -n "$VOICE" ]]; then
  VOICE_ESC=$(printf '%s' "$VOICE" | sed 's/"/`"/g')
  PS+=" \$s.SelectVoice(\"$VOICE_ESC\");"
fi

if [[ -n "$RATE" ]]; then
  PS+=" \$s.Rate=[int]$RATE;"
fi

if [[ -n "$VOLUME" ]]; then
  PS+=" \$s.Volume=[int]$VOLUME;"
fi

TEXT_ESC=$(printf '%s' "$TEXT" | sed 's/"/`"/g')
PS+=" \$s.Speak(\"$TEXT_ESC\");"

powershell.exe -NoProfile -Command "$PS" >/dev/null
```

