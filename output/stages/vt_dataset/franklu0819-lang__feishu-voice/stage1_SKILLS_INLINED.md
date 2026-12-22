---
name: feishu-voice
description: 飞书语音消息发送技能。将文本转换为语音并发送到飞书，支持 TTS 生成、格式转换、时长读取、文件上传和消息发送。
metadata: {
  "openclaw": {
    "requires": {
      "bins": ["ffmpeg", "ffprobe", "jq"],
      "env": ["FEISHU_APP_ID", "FEISHU_APP_SECRET", "ZHIPU_API_KEY"],
      "skills": ["zhipu-tts"]
    }
  }
}
---

# 飞书语音消息发送技能

将文本转换为语音消息发送到飞书，支持在飞书聊天窗口直接播放。

## 功能特性

- ✅ TTS 文字转语音（使用 zhipu-tts）
- ✅ 自动转换为 opus 格式（飞书要求）
- ✅ 读取音频时长
- ✅ 上传到飞书服务器
- ✅ 发送可播放的语音消息
- ✅ 支持多种声音和语速

## 前置要求

### 环境变量

```bash
# 飞书配置
export FEISHU_APP_ID="cli_xxx"              # 飞书应用 ID
export FEISHU_APP_SECRET="your_secret"      # 飞书应用密钥
export FEISHU_RECEIVER="ou_xxx"             # 接收者 Open ID（可选，默认从上下文获取）

# 智谱 AI 配置（用于 TTS）
export ZHIPU_API_KEY="your_zhipu_key"       # 智谱 API 密钥
```

### 必需工具

- `ffmpeg` - 音频格式转换
- `ffprobe` - 读取音频信息
- `jq` - JSON 处理

### 依赖技能

- `zhipu-tts` - 文字转语音

## 使用方法

### 基本用法

```bash
# 发送语音消息
bash scripts/send_voice.sh "你好，这是一条语音消息"
```

### 高级选项

```bash
# 指定声音和语速
bash scripts/send_voice.sh "你好" tongtong 1.2

# 可用声音：
# - tongtong (彤彤) - 默认女声，平衡音色
# - chuichui (锤锤) - 男声，深沉音色
# - xiaochen (小陈) - 年轻声音

# 语速范围：0.5 - 2.0（默认 1.0）
```

## 脚本说明

### send_voice.sh

主脚本，完整的语音消息发送流程。

**用法：**
```bash
bash scripts/send_voice.sh <文本> [声音] [语速]
```

**参数：**
- `文本` (必需): 要转换为语音的文字
- `声音` (可选): tongtong, chuichui, xiaochen（默认：tongtong）
- `语速` (可选): 0.5-2.0（默认：1.0）

**环境变量：**
- `FEISHU_APP_ID`: 飞书应用 ID
- `FEISHU_APP_SECRET`: 飞书应用密钥
- `FEISHU_RECEIVER`: 接收者 Open ID（可选）

### 流程说明

1. **TTS 生成**: 使用 zhipu-tts 生成 WAV 格式音频
2. **格式转换**: 使用 ffmpeg 转换为 opus 格式
3. **读取时长**: 使用 ffprobe 获取音频时长（秒）
4. **上传文件**: 上传到飞书，指定 `file_type=opus` 和 `duration`
5. **发送消息**: 发送 `msg_type=audio` 消息

## 技术细节

### 音频格式要求

飞书语音消息要求：
- **格式**: opus (OGG 容器)
- **编码**: libopus
- **比特率**: 24k
- **采样率**: 24000 Hz
- **声道**: 单声道

### Duration 参数

**关键**: 必须在上传时提供 `duration` 参数（整数秒），否则时长显示为 0。

```bash
# 正确的上传方式
curl -X POST "https://open.feishu.cn/open-apis/im/v1/files" \
  -F "file=@voice.opus" \
  -F "file_type=opus" \
  -F "duration=6"          # ← 关键参数
```

### API 端点

| 端点 | 用途 |
|------|------|
| `/auth/v3/tenant_access_token/internal` | 获取访问令牌 |
| `/im/v1/files` | 上传文件 |
| `/im/v1/messages` | 发送消息 |

## 故障排查

### 语音没有时长

**问题**: 发送的语音消息时长显示为 0

**解决**: 确保在上传时传递了 `duration` 参数（整数秒）

```bash
# 获取时长（四舍五入）
DURATION=$(ffprobe -v error -show_entries format=duration \
  -of default=noprint_wrappers=1:nokey=1 voice.opus | awk '{printf "%.0f", $1}')

# 上传时带上 duration
curl ... -F "duration=$DURATION"
```

### 无法播放

**问题**: 语音消息无法播放

**可能原因**:
1. 格式不是 opus
2. `file_type` 参数错误
3. 文件损坏

**解决**:
```bash
# 检查格式
ffprobe voice.opus

# 重新转换
ffmpeg -i input.wav -c:a libopus -b:a 24k voice.opus
```

### API 权限错误

**问题**: 上传时返回权限错误

**解决**: 确保飞书应用有以下权限：
- `im:message`
- `im:message:send_as_bot`

## 完整示例

```bash
# 设置环境变量
export FEISHU_APP_ID="your_app_id_here"
export FEISHU_APP_SECRET="your_app_secret_here"
export ZHIPU_API_KEY="your_zhipu_key_here"

# 发送语音
bash /root/.openclaw/workspace/skills/feishu-voice/scripts/send_voice.sh \
  "你好，这是一条测试语音消息。"
```

## 注意事项

1. **时长限制**: 智谱 TTS 单次最多 1024 字符
2. **整数时长**: duration 必须是整数（四舍五入）
3. **opus 格式**: 飞书只接受 opus 格式的音频消息
4. **文件清理**: 临时文件会自动清理

## 相关技能

- `zhipu-tts`: 文字转语音
- `zhipu-asr`: 语音转文字

## [Additional Markdown]

### README.md

# 飞书语音消息发送技能

将文本转换为语音消息并发送到飞书，支持在飞书聊天窗口直接播放。

## 功能特性

- ✅ TTS 文字转语音（使用 zhipu-tts）
- ✅ 自动转换为 opus 格式（飞书要求）
- ✅ 读取音频时长
- ✅ 上传到飞书服务器
- ✅ 发送可播放的语音消息
- ✅ 支持多种声音和语速

## 前置要求

### 环境变量

```bash
# 飞书配置
export FEISHU_APP_ID="cli_xxx"              # 飞书应用 ID
export FEISHU_APP_SECRET="your_secret"      # 飞书应用密钥
export FEISHU_RECEIVER="ou_xxx"             # 接收者 Open ID（可选，默认从上下文获取）

# 智谱 AI 配置（用于 TTS）
export ZHIPU_API_KEY="your_zhipu_key"       # 智谱 API 密钥
```

### 必需工具

- `ffmpeg` - 音频格式转换
- `ffprobe` - 读取音频信息
- `jq` - JSON 处理

### 依赖技能

- `zhipu-tts` - 文字转语音

## 快速开始

```bash
# 安装依赖（如果需要）
sudo apt-get install ffmpeg ffprobe jq

# 设置环境变量
export FEISHU_APP_ID="your_app_id"
export FEISHU_APP_SECRET="your_app_secret"
export ZHIPU_API_KEY="your_zhipu_key"

# 发送语音消息（默认声音）
bash scripts/send_voice.sh "你好，这是一条语音消息"

# 指定声音和语速
bash scripts/send_voice.sh "你好" tongtong 1.2
```

## 可用声音

- **tongtong** (彤彤) - 默认女声，平衡音色
- **chuichui** (锤锤) - 男声，深沉音色
- **xiaochen** (小陈) - 年轻声音

## 语速范围

- 0.5 - 2.0（默认 1.0）

## 技术细节

### 音频格式要求

飞书语音消息要求：
- **格式**: opus (OGG 容器)
- **编码**: libopus
- **比特率**: 24k
- **采样率**: 24000 Hz
- **声道**: 单声道

### Duration 参数

**关键**: 必须在上传时提供 `duration` 参数（整数秒），否则时长显示为 0。

## 使用场景

- 📢 飞书机器人语音通知
- 🤖 智能客服语音回复
- 📝 自动语音播报
- 🎙️ 语音消息群发
- 👥 飞书群语音互动

## 故障排查

### 语音没有时长

**问题**: 发送的语音消息时长显示为 0

**解决**: 确保在上传时传递了 `duration` 参数（整数秒）

### 无法播放

**可能原因**:
1. 格式不是 opus
2. `file_type` 参数错误
3. 文件损坏

## Author

franklu0819-lang

## License

MIT


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "franklu0819-lang",
  "slug": "feishu-voice",
  "displayName": "Feishu Voice",
  "latest": {
    "version": "1.0.1",
    "publishedAt": 1771687579996,
    "commit": "https://github.com/openclaw/skills/commit/5a59d70194955abfc39629b41690c2ac4d0e0471"
  },
  "history": []
}
```

### package.json

```json
{
  "name": "feishu-voice",
  "version": "1.0.0",
  "description": "飞书语音消息发送技能。将文本转换为语音并发送到飞书，支持 TTS 生成、格式转换、时长读取、文件上传和消息发送",
  "keywords": ["feishu", "voice", "tts", "audio", "messaging", "chinese"],
  "author": "franklu0819-lang",
  "license": "MIT",
  "openclaw": {
    "requires": {
      "bins": ["ffmpeg", "ffprobe", "jq"],
      "env": ["FEISHU_APP_ID", "FEISHU_APP_SECRET", "ZHIPU_API_KEY"],
      "skills": ["zhipu-tts"]
    }
  }
}
```

### scripts/send_voice.sh

```shell
#!/bin/bash
# 飞书语音消息发送脚本
# 将文本转换为语音并发送到飞书

set -e

# 配置（从环境变量读取）
APP_ID="${FEISHU_APP_ID}"
APP_SECRET="${FEISHU_APP_SECRET}"
RECEIVER="${FEISHU_RECEIVER}"
VOICE="${FEISHU_VOICE:-tongtong}"
SPEED="${FEISHU_SPEED:-1.0}"

# 参数检查
TEXT="$1"
VOICE_PARAM="$2"
SPEED_PARAM="$3"

if [ -z "$TEXT" ]; then
  echo "❌ 错误：缺少文本参数"
  echo ""
  echo "用法: $0 <文本> [声音] [语速]"
  echo ""
  echo "参数："
  echo "  文本   - 要转换为语音的文字（必需）"
  echo "  声音   - tongtong(默认), chuichui, xiaochen"
  echo "  语速   - 0.5-2.0（默认 1.0）"
  echo ""
  echo "示例："
  echo "  $0 \"你好，这是一条语音消息\""
  echo "  $0 \"你好\" xiaochen 1.2"
  exit 1
fi

# 如果提供了参数，覆盖默认值
[ -n "$VOICE_PARAM" ] && VOICE="$VOICE_PARAM"
[ -n "$SPEED_PARAM" ] && SPEED="$SPEED_PARAM"

# 显示任务信息
echo "🎤 飞书语音消息发送"
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo "📝 文本: $TEXT"
echo "🎙️  声音: $VOICE"
echo "⚡ 语速: $SPEED"
echo "👤 接收者: ${RECEIVER:0:20}..."
echo ""

# 1. 获取飞书访问令牌
echo "🔑 获取飞书 token..."
TOKEN=$(curl -s -X POST "https://open.feishu.cn/open-apis/auth/v3/tenant_access_token/internal" \
  -H "Content-Type: application/json" \
  -d "{\"app_id\": \"$APP_ID\", \"app_secret\": \"$APP_SECRET\"}" | jq -r '.tenant_access_token')

if [ "$TOKEN" = "null" ] || [ -z "$TOKEN" ]; then
  echo "❌ 获取 token 失败"
  exit 1
fi
echo "✅ Token 获取成功"

# 2. 生成 WAV 音频（使用 zhipu-tts）
echo ""
echo "🎙️ 生成 TTS 音频..."
WORKSPACE="/root/.openclaw/workspace"
TTS_SCRIPT="$WORKSPACE/skills/zhipu-tts/scripts/text_to_speech.sh"

if [ ! -f "$TTS_SCRIPT" ]; then
  echo "❌ 错误：找不到 zhipu-tts 脚本"
  echo "   路径: $TTS_SCRIPT"
  exit 1
fi

bash "$TTS_SCRIPT" "$TEXT" "$VOICE" "$SPEED" wav /tmp/feishu-voice-temp.wav > /dev/null 2>&1

if [ ! -f /tmp/feishu-voice-temp.wav ]; then
  echo "❌ TTS 生成失败"
  exit 1
fi
echo "✅ TTS 音频生成完成"

# 3. 转换为 opus 格式
echo ""
echo "🔄 转换为 opus 格式..."
ffmpeg -y -i /tmp/feishu-voice-temp.wav \
  -c:a libopus \
  -b:a 24k \
  /tmp/feishu-voice.opus > /dev/null 2>&1

if [ ! -f /tmp/feishu-voice.opus ]; then
  echo "❌ 格式转换失败"
  exit 1
fi
echo "✅ 格式转换完成"

# 4. 读取音频时长并转换为毫秒
echo ""
echo "⏱️  读取音频时长..."
EXACT_DURATION=$(ffprobe -v error -show_entries format=duration \
  -of default=noprint_wrappers=1:nokey=1 /tmp/feishu-voice.opus)

if [ -z "$EXACT_DURATION" ]; then
  echo "❌ 无法读取时长"
  exit 1
fi

# 转换为毫秒（飞书 API 要求）
DURATION_MS=$(awk "BEGIN {printf \"%.0f\", $EXACT_DURATION * 1000}")

echo "✅ 时长: ${EXACT_DURATION}秒 (${DURATION_MS}毫秒)"

# 5. 上传文件到飞书（duration 用毫秒）
echo ""
echo "📤 上传到飞书服务器..."
UPLOAD_RESPONSE=$(curl -s -X POST "https://open.feishu.cn/open-apis/im/v1/files" \
  -H "Authorization: Bearer $TOKEN" \
  -F "file=@/tmp/feishu-voice.opus" \
  -F "file_type=opus" \
  -F "file_name=voice.opus" \
  -F "duration=$DURATION_MS")

UPLOAD_CODE=$(echo "$UPLOAD_RESPONSE" | jq -r '.code')
if [ "$UPLOAD_CODE" != "0" ]; then
  echo "❌ 上传失败"
  echo "$UPLOAD_RESPONSE" | jq .
  exit 1
fi

FILE_KEY=$(echo "$UPLOAD_RESPONSE" | jq -r '.data.file_key')
echo "✅ 文件上传成功 (file_key: ${FILE_KEY:0:30}...)"

# 6. 发送音频消息（duration 用毫秒）
echo ""
echo "📨 发送音频消息..."
SEND_RESPONSE=$(curl -s -X POST "https://open.feishu.cn/open-apis/im/v1/messages?receive_id_type=open_id" \
  -H "Authorization: Bearer $TOKEN" \
  -H "Content-Type: application/json" \
  -d "{
    \"receive_id\": \"$RECEIVER\",
    \"msg_type\": \"audio\",
    \"content\": \"{\\\"file_key\\\": \\\"$FILE_KEY\\\", \\\"duration\\\": $DURATION_MS}\"
  }")

SEND_CODE=$(echo "$SEND_RESPONSE" | jq -r '.code')
if [ "$SEND_CODE" != "0" ]; then
  echo "❌ 发送失败"
  echo "$SEND_RESPONSE" | jq .
  exit 1
fi

# 7. 清理临时文件
rm -f /tmp/feishu-voice-temp.wav /tmp/feishu-voice.opus

# 8. 完成
echo ""
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo "🎉 语音消息发送成功！"
echo ""
echo "📊 统计信息："
echo "   • 文本长度: ${#TEXT} 字符"
DUR_SEC=$(awk "BEGIN {printf \"%.1f\", $DURATION_MS / 1000}")
echo "   • 音频时长: ${DUR_SEC} 秒"
echo "   • 使用声音: $VOICE"
echo "   • 语速: $SPEED"
echo ""
```

### scripts/send_voice_auto.sh

```shell
#!/bin/bash
# 飞书语音消息发送脚本（智能语速版本）
# 根据要说的内容自动调整语速

set -e

# 配置
APP_ID="${FEISHU_APP_ID}"
APP_SECRET="${FEISHU_APP_SECRET}"
RECEIVER="${FEISHU_RECEIVER}"
DEFAULT_VOICE="${FEISHU_VOICE:-tongtong}"
DEFAULT_SPEED="${FEISHU_SPEED:-1.2}"  # 默认 1.2 倍速

# 参数
TEXT="$1"
VOICE_PARAM="$2"
SPEED_PARAM="$3"

if [ -z "$TEXT" ]; then
  echo "❌ 错误：缺少文本参数"
  exit 1
fi

# 智能语速计算
TEXT_LENGTH=${#TEXT}
if [ -n "$SPEED_PARAM" ]; then
  # 用户手动指定了语速
  SPEED="$SPEED_PARAM"
else
  # 根据文本长度自动调整语速
  if [ "$TEXT_LENGTH" -lt 20 ]; then
    SPEED="1.0"  # 短文本，正常语速
  elif [ "$TEXT_LENGTH" -lt 50 ]; then
    SPEED="1.2"  # 中等文本，稍快
  elif [ "$TEXT_LENGTH" -lt 100 ]; then
    SPEED="1.3"  # 长文本，较快
  else
    SPEED="1.5"  # 超长文本，快速阅读
  fi
fi

VOICE="${VOICE_PARAM:-$DEFAULT_VOICE}"

# 显示任务信息
echo "🎤 飞书语音消息发送（智能语速）"
echo "━━━━━━━━━━━━━━━━━━━━━━━━"
echo "📝 文本: $TEXT"
echo "📏 长度: $TEXT_LENGTH 字符"
echo "🎙️  声音: $VOICE"
echo "⚡ 语速: $SPEED (自动调整)"
echo "👤 接收者: ${RECEIVER:0:20}..."
echo ""

# 获取 token
TOKEN=$(curl -s -X POST "https://open.feishu.cn/open-apis/auth/v3/tenant_access_token/internal" \
  -H "Content-Type: application/json" \
  -d "{\"app_id\": \"$APP_ID\", \"app_secret\": \"$APP_SECRET\"}" | jq -r '.tenant_access_token')

# 生成 WAV 音频
echo "🎙️ 生成 TTS 音频..."
WORKSPACE="/root/.openclaw/workspace"
bash "$WORKSPACE/skills/zhipu-tts/scripts/text_to_speech.sh" "$TEXT" "$VOICE" "$SPEED" wav /tmp/feishu-voice-temp.wav > /dev/null 2>&1

# 转换为 opus
echo "🔄 转换为 opus 格式..."
ffmpeg -y -i /tmp/feishu-voice-temp.wav -c:a libopus -b:a 24k /tmp/feishu-voice.opus > /dev/null 2>&1

# 读取时长（毫秒）
EXACT_DURATION=$(ffprobe -v error -show_entries format=duration -of default=noprint_wrappers=1:nokey=1 /tmp/feishu-voice.opus)
DURATION_MS=$(awk "BEGIN {printf \"%.0f\", $EXACT_DURATION * 1000}")

echo "⏱️  时长: $(awk "BEGIN {printf \"%.1f\", $DURATION_MS / 1000}") 秒"

# 上传
UPLOAD_RESPONSE=$(curl -s -X POST "https://open.feishu.cn/open-apis/im/v1/files" \
  -H "Authorization: Bearer $TOKEN" \
  -F "file=@/tmp/feishu-voice.opus" \
  -F "file_type=opus" \
  -F "file_name=voice.opus" \
  -F "duration=$DURATION_MS")

UPLOAD_CODE=$(echo "$UPLOAD_RESPONSE" | jq -r '.code')
if [ "$UPLOAD_CODE" != "0" ]; then
  echo "❌ 上传失败"
  echo "$UPLOAD_RESPONSE" | jq .
  rm -f /tmp/feishu-voice-temp.wav /tmp/feishu-voice.opus
  exit 1
fi

FILE_KEY=$(echo "$UPLOAD_RESPONSE" | jq -r '.data.file_key')

# 发送消息
SEND_RESPONSE=$(curl -s -X POST "https://open.feishu.cn/open-apis/im/v1/messages?receive_id_type=open_id" \
  -H "Authorization: Bearer $TOKEN" \
  -H "Content-Type: application/json" \
  -d "{
    \"receive_id\": \"$RECEIVER\",
    \"msg_type\": \"audio\",
    \"content\": \"{\\\"file_key\\\": \\\"$FILE_KEY\\\", \\\"duration\\\": $DURATION_MS\"
  }")

SEND_CODE=$(echo "$SEND_RESPONSE" | jq -r '.code')
if [ "$SEND_CODE" != "0" ]; then
  echo "❌ 发送失败"
  echo "$SEND_RESPONSE" | jq .
  rm -f /tmp/feishu-voice-temp.wav /tmp/feishu-voice.opus
  exit 1
fi

# 清理
rm -f /tmp/feishu-voice-temp.wav /tmp/feishu-voice.opus

# 完成
echo "📨 发送完成"
echo ""
echo "━━━━━━━━━━━━━━━━━━━━━━━━"
echo "🎉 语音消息发送成功！"
echo ""
echo "📊 本次统计："
echo "   • 文本长度: $TEXT_LENGTH 字符"
echo "   • 音频时长: $(awk "BEGIN {printf \"%.1f\", $DURATION_MS / 1000}") 秒"
echo "   • 使用语速: $SPEED"
echo "   • 使用声音: $VOICE"
echo ""
```

