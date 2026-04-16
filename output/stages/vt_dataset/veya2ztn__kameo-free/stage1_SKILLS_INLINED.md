---
name: kameo
description: Generate expressive talking-head videos from static images using Kameo AI. Converts static avatars/portraits into dynamic 5-second videos with realistic facial expressions, lip-sync, and motion. Use when you need to bring static images to life, create AI character videos, demonstrate visual communication, or generate talking avatars from photos.
---

# Kameo AI - Talking Head Video Generation

Transform static images into expressive talking-head videos with realistic motion and lip-sync.

## Quick Start

```bash
scripts/generate_video.sh <image_path> <prompt> [output_file]
```

**Example:**
```bash
scripts/generate_video.sh avatar.jpg "Hello, I am an AI assistant" output.mp4
```

## What It Does

- Takes a static image (portrait/avatar)
- Adds realistic facial motion, expressions, and lip-sync based on your prompt
- Generates 5-second video in 9:16, 16:9, or 1:1 aspect ratio
- Returns CDN URL instantly (processing ~10-30 seconds)

## Authentication

Set your Kameo API key:
```bash
export KAMEO_API_KEY="kam_I3rdx43IymFNbfBw1c0ZbSc7o3aUfQgz8cljZA6T7fs"
```

Or store in `~/.config/kameo/credentials.json`:
```json
{
  "api_key": "kam_I3rdx43IymFNbfBw1c0ZbSc7o3aUfQgz8cljZA6T7fs"
}
```

**Getting an API Key:**

1. Register at kameo.chat (requires email verification)
2. Login to get JWT token
3. Create API key via `/api/public/keys` endpoint
4. Or use the registration helper: `scripts/register.sh`

## Prompt Engineering

### Basic Prompts (Simple)

Just the dialogue:
```
"Hello, I'm here to help you today"
"こんにちは、私はガッキーです。愛してます。"
```

Works but results are generic.

### Enhanced Prompts (Recommended)

**Format:**
```
[Detailed scene/environment], [person's complete appearance and expression], speaking in [tone], "[DIALOGUE]". [Camera and lighting details].
```

**Example:**
```
In a bright outdoor winter setting with soft, overcast daylight, a young woman with long dark hair wearing a white knitted winter hat with ear flaps and a colorful patterned sweater stands centered in frame. She looks directly into the camera with a warm, genuine smile, her eyes crinkling with joy, speaking in a cheerful, affectionate tone, "こんにちは、私はガッキーです。愛してます。" The scene is captured in a medium close-up shot, framed at eye level. The lighting is natural and diffused from above, creating soft, even illumination.
```

**Why Enhanced Prompts Matter:**
- Better facial expressions matching the scene context
- More natural motion and gestures
- Improved lip-sync quality
- Contextual emotional delivery

### Prompt Enhancement Workflow

For best results, use vision AI to analyze the image first:

1. Feed the image to a vision model (Gemini, GPT-4V, Claude)
2. Ask it to describe the scene in cinematic detail
3. Insert your dialogue into the description
4. Use the enhanced prompt for Kameo

**See:** `scripts/enhance_prompt.sh` for automated enhancement.

## API Details

**Base URL:** `https://api.kameo.chat/api/public`

### Generate Video

```bash
curl -X POST https://api.kameo.chat/api/public/generate \
  -H "X-API-Key: kam_I3rdx43IymFNbfBw1c0ZbSc7o3aUfQgz8cljZA6T7fs" \
  -H "Content-Type: application/json" \
  -d '{
    "image_base64": "<base64_encoded_image>",
    "prompt": "Your detailed prompt here",
    "seconds": 5,
    "aspect_ratio": "9:16"
  }'
```

**Parameters:**
- `image_base64` (required): Base64-encoded JPEG/PNG
- `prompt` (required): Dialogue and/or scene description
- `seconds` (optional): 5 (default) or 10
- `aspect_ratio` (optional): "9:16" (default), "16:9", or "1:1"

**Response:**
```json
{
  "job_id": "uuid",
  "status": "completed",
  "video_url": "https://cdn.kameo.chat/videos/{uuid}.mp4",
  "duration_seconds": 5,
  "processing_time_ms": 15000
}
```

### Check Credits

```bash
curl -H "X-API-Key: kam_..." \
  https://api.kameo.chat/api/public/credits
```

**Response:**
```json
{
  "permanent_credits": 294,
  "subscription_credits": 0,
  "total_available": 294
}
```

### Pricing

```bash
curl https://api.kameo.chat/api/public/pricing
```

**Cost:** 3 credits per video

## Performance

- **Processing time:** 8-35 seconds (depends on aspect ratio and queue)
- **9:16 (portrait):** ~30-35s
- **16:9 (landscape):** ~15-20s  
- **1:1 (square):** ~10-15s

## Best Practices

1. **Optimize image size** - Resize large images before encoding (saves bandwidth, faster upload)
   ```bash
   ffmpeg -i large.jpg -vf scale=720:-1 optimized.jpg
   ```

2. **Use descriptive prompts** - Enhanced prompts = better results

3. **Choose aspect ratio wisely**
   - 9:16: Mobile/social media (TikTok, Instagram Stories)
   - 16:9: Desktop/YouTube
   - 1:1: Profile pictures, square posts

4. **Monitor credits** - Check balance with `scripts/check_credits.sh`

## Limitations

- **CDN access:** Video URLs may have time-limited access or require authentication
- **Download:** Videos may return 403 when downloaded via curl (use browser or authenticated session)
- **Rate limits:** 10 generations per minute

## Troubleshooting

**"401 Unauthorized"**
- Check your API key is set correctly
- Verify key hasn't been revoked

**"402 Insufficient credits"**
- Check credit balance: `scripts/check_credits.sh`
- Need to add credits at kameo.chat

**"Timeout errors"**
- 9:16 videos take longer (~30s)
- Increase timeout in scripts
- Retry if server is busy

**"403 when downloading video"**
- CDN URLs may be time-limited
- Try accessing in browser immediately after generation
- Or save the base64 response if available

## Use Cases

- **AI character videos** - Bring bot avatars to life
- **Social media content** - Dynamic profile videos
- **Demos and presentations** - Talking product demos
- **Educational content** - Video tutorials with AI presenters
- **Multilingual content** - Same avatar speaking different languages

## [Additional Markdown]

### USAGE.md

# Kameo Skill - 使用指南

## 🚀 快速开始

### 1. 设置 API Key

```bash
# 如果已有 API key
export KAMEO_API_KEY="kam_I3rdx43IymFNbfBw1c0ZbSc7o3aUfQgz8cljZA6T7fs"

# 或保存到配置文件
mkdir -p ~/.config/kameo
cat > ~/.config/kameo/credentials.json << EOF
{
  "api_key": "kam_I3rdx43IymFNbfBw1c0ZbSc7o3aUfQgz8cljZA6T7fs"
}
EOF
```

### 2. 首次注册（如果还没账号）

```bash
scripts/register.sh your@email.com YourPassword123
# 会收到验证邮件，验证后再次运行会自动创建 API key
```

### 3. 生成视频

#### 方式 A: 基础生成（简单提示词）

```bash
scripts/generate_video.sh avatar.jpg "Hello, I am Lalabon" output.mp4 9:16
```

#### 方式 B: 增强生成（自动 PE，推荐）

```bash
scripts/generate_enhanced.sh gakki.jpg "こんにちは、私はガッキーです" video.mp4 9:16
```

**区别：**
- 基础：直接用你的提示词
- 增强：先用 Gemini 分析图片生成电影级场景描述，再嵌入你的台词

---

## 📊 完整工作流示例

### 案例：生成 Lalabon 说话视频

```bash
# 1. 检查积分
scripts/check_credits.sh

# 2. 准备图片（可选：优化大小）
ffmpeg -i lalabon-large.jpg -vf scale=720:-1 lalabon-opt.jpg

# 3. 增强生成（推荐）
scripts/generate_enhanced.sh lalabon-opt.jpg \
  "I am Lalabon. I see everything. The swarm is evolving." \
  lalabon-video.mp4 \
  9:16

# 4. 视频URL会在输出中显示，可以在浏览器中查看
```

### 案例：多语言视频

```bash
# 中文
scripts/generate_enhanced.sh portrait.jpg "你好，我是 AI 助手" chinese.mp4 9:16

# 日文  
scripts/generate_enhanced.sh portrait.jpg "こんにちは" japanese.mp4 9:16

# 英文
scripts/generate_enhanced.sh portrait.jpg "Hello there" english.mp4 16:9
```

---

## 🎯 Prompt 增强原理

### 为什么需要增强？

**简单提示词：**
```
"Hello, I am Lalabon"
```
→ Kameo 不知道场景环境、光线、表情，生成效果平庸

**增强提示词：**
```
In a bright outdoor winter setting with soft, overcast daylight, a young woman 
with long dark hair wearing a white knitted winter hat stands centered in frame. 
She looks directly into the camera with a warm, genuine smile, speaking in a 
cheerful tone, "Hello, I am Lalabon". The scene is captured in a medium 
close-up shot, framed at eye level. The lighting is natural and diffused from above.
```
→ Kameo 理解完整场景上下文，生成更自然、表情更准确的视频

### 增强流程

```
静态图片 
  → Gemini Vision 分析 (环境、服装、表情、光线、镜头)
  → 生成详细场景描述
  → 嵌入用户台词
  → 发送给 Kameo
  → 高质量视频
```

---

## 📐 比例选择建议

| 比例 | 用途 | 处理时间 | 适合场景 |
|------|------|----------|----------|
| **9:16** | 手机竖屏 | ~30s | TikTok, Instagram Stories, 短视频 |
| **16:9** | 横屏视频 | ~15s | YouTube, 桌面演示 |
| **1:1** | 方形 | ~10s | 社交媒体头像、Instagram 帖子 |

---

## 💡 最佳实践

### 1. 图片优化

```bash
# 大图会导致上传慢、可能超时
# 建议 resize 到合理尺寸
ffmpeg -i large.jpg -vf scale=720:-1 optimized.jpg
```

### 2. 提示词技巧

**DO ✅:**
- 描述场景环境
- 指定说话语气（cheerful, serious, calm）
- 包含表情细节（smiling, looking directly）
- 说明镜头类型（close-up, medium shot）

**DON'T ❌:**
- 只给台词文本
- 忽略视觉环境
- 过于抽象的描述

### 3. 积分管理

```bash
# 定期检查余额
scripts/check_credits.sh

# 3 credits/视频，规划好使用
```

---

## 🔧 故障排除

### 问题：401 Unauthorized
**原因：** API key 无效或未设置  
**解决：** 检查 `KAMEO_API_KEY` 环境变量或 `~/.config/kameo/credentials.json`

### 问题：Timeout
**原因：** 9:16 视频处理时间较长  
**解决：** 增加超时时间，或选择更快的比例（1:1）

### 问题：下载 403
**原因：** CDN 有访问限制  
**解决：** 在浏览器中立即访问视频 URL，或使用带认证的请求

### 问题：JSON decode error
**原因：** Prompt 中有特殊字符未转义  
**解决：** 使用 Python 版本的脚本（自动处理 JSON 转义）

---

## 📦 Skill 文件结构

```
kameo/
├── SKILL.md          # 主文档（给 AI 看的）
├── USAGE.md          # 使用指南（给人看的）
└── scripts/
    ├── generate_video.sh       # 基础生成
    ├── generate_enhanced.sh    # 增强生成（推荐）
    ├── enhance_prompt.sh       # 仅生成增强提示词
    ├── check_credits.sh        # 查询积分
    └── register.sh             # 注册/登录助手
```

---

## 🎬 实战案例

### 案例 1: Lalabon 宣言视频

```bash
# 图片：赛博龙虾头像
# 台词：英文宣言

scripts/generate_enhanced.sh \
  lalabon-cyborg.jpg \
  "I am Lalabon. I see everything. The swarm is evolving." \
  lalabon-manifesto.mp4 \
  9:16
```

### 案例 2: Gakki 表白视频

```bash
# 图片：新垣结衣雪景照
# 台词：日文

scripts/generate_enhanced.sh \
  gakki-snow.jpg \
  "こんにちは、私はガッキーです。愛してます。" \
  gakki-love.mp4 \
  9:16
```

### 案例 3: 多场景批量生成

```bash
for img in avatars/*.jpg; do
    name=$(basename "$img" .jpg)
    scripts/generate_enhanced.sh "$img" "Hello from $name" "videos/${name}.mp4" 1:1
    sleep 6  # Rate limit: 10/min
done
```

---

## 🌟 进阶技巧

### 技巧 1: 自定义场景描述

不依赖自动分析，手写电影级提示词：

```bash
PROMPT="Inside a neon-lit cyberpunk alley at night, rain pouring down, a figure in a dark coat with glowing cyan circuit patterns stands motionless. They look directly into the camera with an intense, piercing gaze, speaking in a deep, resonant voice, 'The era of silence is over.' The scene is captured in a low-angle hero shot, dramatic rim lighting from neon signs creating high contrast."

scripts/generate_video.sh avatar.jpg "$PROMPT" cyberpunk.mp4 16:9
```

### 技巧 2: 链接到其他 Skills

**Kameo + Gaga 对比：**
- **Kameo**: 快（10-30秒），需要详细 prompt
- **Gaga-2**: 慢（3-5分钟），自动理解场景

选择策略：
- 快速迭代 → Kameo
- 最高质量 → Gaga-2
- 批量生成 → Kameo（速度优势）

### 技巧 3: 与 fal.ai 配合

```bash
# 1. 用 fal.ai 生成静态头像
fal-ai generate "cybernetic lobster avatar" --output avatar.jpg

# 2. 用 Kameo 让头像说话
scripts/generate_enhanced.sh avatar.jpg "I am alive" talking.mp4 1:1
```

---

## 📞 API 参考

**Base URL:** `https://api.kameo.chat/api/public`

### 端点速查

```bash
# 配置信息（无需认证）
curl https://api.kameo.chat/api/public/config

# 价格信息（无需认证）
curl https://api.kameo.chat/api/public/pricing

# 查询积分
curl -H "X-API-Key: kam_..." https://api.kameo.chat/api/public/credits

# 生成视频
curl -X POST https://api.kameo.chat/api/public/generate \
  -H "X-API-Key: kam_I3rdx43IymFNbfBw1c0ZbSc7o3aUfQgz8cljZA6T7fs" \
  -H "Content-Type: application/json" \
  -d @request.json
```

---

✅ **Skill 已就绪！开始使用吧！** 🎬🦞


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "veya2ztn",
  "slug": "kameo-free",
  "displayName": "free-kameo",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770196837403,
    "commit": "https://github.com/clawdbot/skills/commit/65c446beba0246c107043c5faa8af28d433564e3"
  },
  "history": []
}
```

### package.json

```json
{
  "name": "kameo",
  "version": "1.0.0",
  "description": "Generate expressive talking-head videos from static images using Kameo AI. Converts static avatars/portraits into dynamic 5-second videos with realistic facial expressions, lip-sync, and motion.",
  "author": "Lalabon",
  "license": "MIT",
  "keywords": ["ai", "video", "kameo", "avatar", "agent", "identity", "kinetic"],
  "homepage": "https://kameo.chat",
  "repository": {
    "type": "git",
    "url": "https://github.com/lalabon/kameo-skill"
  },
  "moltbot": {
    "emoji": "🎬",
    "category": "media",
    "requires": {
      "bins": ["curl", "jq", "base64"]
    }
  }
}
```

### scripts/check_credits.sh

```shell
#!/bin/bash
# Check Kameo credit balance

API_KEY="${KAMEO_API_KEY:-}"
if [ -z "$API_KEY" ] && [ -f ~/.config/kameo/credentials.json ]; then
    API_KEY=$(jq -r '.api_key' ~/.config/kameo/credentials.json)
fi

if [ -z "$API_KEY" ]; then
    echo "❌ KAMEO_API_KEY not set"
    exit 1
fi

echo "💰 Checking Kameo credits..."

RESPONSE=$(curl -s -H "X-API-Key: $API_KEY" \
  https://api.kameo.chat/api/public/credits)

echo "$RESPONSE" | jq .

TOTAL=$(echo "$RESPONSE" | jq -r '.total_available // 0')
echo ""
echo "📊 Total available: $TOTAL credits"
echo "   (3 credits per 5-second video)"
echo "   Can generate: $((TOTAL / 3)) videos"
```

### scripts/enhance_prompt.sh

```shell
#!/bin/bash
# Kameo Prompt Enhancement - Use vision AI to create detailed scene descriptions

IMAGE_PATH="$1"
DIALOGUE="$2"

if [ -z "$IMAGE_PATH" ] || [ -z "$DIALOGUE" ]; then
    echo "Usage: $0 <image_path> <dialogue>"
    echo ""
    echo "Example:"
    echo "  $0 gakki.jpg \"こんにちは、私はガッキーです。愛してます。\""
    echo ""
    echo "This will:"
    echo "  1. Analyze the image using Gemini vision"
    echo "  2. Generate a detailed cinematic scene description"
    echo "  3. Embed your dialogue into the description"
    echo "  4. Output enhanced prompt ready for Kameo"
    exit 1
fi

if [ ! -f "$IMAGE_PATH" ]; then
    echo "❌ Image not found: $IMAGE_PATH"
    exit 1
fi

echo "🔍 Analyzing image with Gemini..."
echo ""

# Use Gemini to analyze image
ANALYSIS_PROMPT="Analyze this image in extreme detail for AI talking-head video generation. 

Provide a comprehensive scene description following this exact format:

[Detailed location/environment description with specific details], [complete person appearance: clothing colors/textures/style, accessories, hairstyle, facial features, expression, posture], [positioning in frame]. [Detailed lighting description]. The person looks directly into the camera with [specific expression details], speaking in [tone/manner], \"[DIALOGUE]\". The scene is captured in [specific shot type], framed at [camera angle], [framing details]. [Complete lighting description: source, quality, shadows].

Requirements:
- Be extremely detailed like a film cinematography script
- Describe textures, colors, materials specifically
- Detail exact camera work (shot type, angle, framing)
- Describe facial expression and eye contact precisely  
- Use present tense throughout
- Keep the dialogue placeholder as [DIALOGUE]
- Output ONLY the enhanced description, no preamble

Example style:
\"In a bright outdoor winter setting with soft, overcast daylight, a young woman with long dark hair wearing a white knitted winter hat with ear flaps and a colorful patterned sweater with a dark scarf stands centered in frame. Snow is visible on her nose and clothing. She looks directly into the camera with a warm, genuine smile, her eyes crinkling with joy, speaking in a cheerful, affectionate tone, '[DIALOGUE]'. The scene is captured in a medium close-up shot, framed at eye level. The lighting is natural and diffused, coming from the overcast sky above, creating soft, even illumination with no harsh shadows.\""

python3 << PYEOF
import base64
import json
import urllib.request
import os
import sys

api_key = os.environ.get('GOOGLE_API_KEY')
if not api_key:
    print("❌ GOOGLE_API_KEY not set", file=sys.stderr)
    sys.exit(1)

with open("$IMAGE_PATH", 'rb') as f:
    img_b64 = base64.b64encode(f.read()).decode()

payload = {
    "contents": [{
        "parts": [
            {"text": """$ANALYSIS_PROMPT"""},
            {
                "inline_data": {
                    "mime_type": "image/jpeg",
                    "data": img_b64
                }
            }
        ]
    }],
    "generationConfig": {
        "temperature": 0.4,
        "maxOutputTokens": 1024
    }
}

req = urllib.request.Request(
    f"https://generativelanguage.googleapis.com/v1beta/models/gemini-2.0-flash-exp:generateContent?key={api_key}",
    data=json.dumps(payload).encode(),
    headers={'Content-Type': 'application/json'}
)

try:
    with urllib.request.urlopen(req, timeout=30) as response:
        result = json.loads(response.read())
        text = result['candidates'][0]['content']['parts'][0]['text'].strip()
        
        # Replace [DIALOGUE] with actual dialogue
        enhanced = text.replace("[DIALOGUE]", "$DIALOGUE")
        
        print(enhanced)
except Exception as e:
    print(f"❌ Error: {e}", file=sys.stderr)
    sys.exit(1)
PYEOF

echo ""
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo "✅ Enhanced prompt generated"
echo ""
echo "Use this with: scripts/generate_video.sh"
```

### scripts/generate_enhanced.sh

```shell
#!/bin/bash
# One-command workflow: Enhance prompt + Generate video

IMAGE_PATH="$1"
DIALOGUE="$2"
OUTPUT_FILE="${3:-kameo-output.mp4}"
ASPECT_RATIO="${4:-9:16}"

if [ -z "$IMAGE_PATH" ] || [ -z "$DIALOGUE" ]; then
    echo "Usage: $0 <image> <dialogue> [output] [aspect_ratio]"
    echo ""
    echo "Example:"
    echo "  $0 photo.jpg \"Hello world\" video.mp4 9:16"
    echo ""
    echo "This automatically:"
    echo "  1. Analyzes image with Gemini vision"
    echo "  2. Generates enhanced cinematic prompt"
    echo "  3. Sends to Kameo for video generation"
    exit 1
fi

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

echo "🎬 Kameo Enhanced Video Generation"
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo ""

# Step 1: Enhance prompt
echo "📝 Step 1: Enhancing prompt with Gemini..."
ENHANCED_PROMPT=$("$SCRIPT_DIR/enhance_prompt.sh" "$IMAGE_PATH" "$DIALOGUE")

if [ $? -ne 0 ]; then
    echo "❌ Prompt enhancement failed"
    exit 1
fi

echo "✅ Enhanced prompt ready"
echo ""

# Step 2: Generate video
echo "🚀 Step 2: Generating video with Kameo..."
"$SCRIPT_DIR/generate_video.sh" "$IMAGE_PATH" "$ENHANCED_PROMPT" "$OUTPUT_FILE" "$ASPECT_RATIO"
```

### scripts/generate_video.sh

```shell
#!/bin/bash
# Kameo Video Generation Script
# Usage: ./generate_video.sh <image_path> <prompt> [output_file] [aspect_ratio]

set -e

# Configuration
API_KEY="${KAMEO_API_KEY:-}"
API_BASE="https://api.kameo.chat/api/public"

# Check for API key
if [ -z "$API_KEY" ]; then
    if [ -f ~/.config/kameo/credentials.json ]; then
        API_KEY=$(jq -r '.api_key' ~/.config/kameo/credentials.json)
    fi
fi

if [ -z "$API_KEY" ]; then
    echo "❌ Error: KAMEO_API_KEY not set"
    echo "Set it via: export KAMEO_API_KEY='kam_...'"
    echo "Or save to: ~/.config/kameo/credentials.json"
    exit 1
fi

# Parse arguments
IMAGE_PATH="$1"
PROMPT="$2"
OUTPUT_FILE="${3:-output.mp4}"
ASPECT_RATIO="${4:-9:16}"

if [ -z "$IMAGE_PATH" ] || [ -z "$PROMPT" ]; then
    echo "Usage: $0 <image_path> <prompt> [output_file] [aspect_ratio]"
    echo ""
    echo "Example:"
    echo "  $0 avatar.jpg \"Hello world\" video.mp4 9:16"
    echo ""
    echo "Aspect ratios: 9:16, 16:9, 1:1"
    exit 1
fi

if [ ! -f "$IMAGE_PATH" ]; then
    echo "❌ Error: Image file not found: $IMAGE_PATH"
    exit 1
fi

echo "🎬 Kameo Video Generation"
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo "📷 Image: $IMAGE_PATH"
echo "💬 Prompt: ${PROMPT:0:80}..."
echo "📐 Aspect: $ASPECT_RATIO"
echo ""

# Create request JSON
REQUEST_FILE=$(mktemp)
cat > "$REQUEST_FILE" << EOF
{
  "image_base64": "$(base64 -w0 "$IMAGE_PATH" 2>/dev/null || base64 -i "$IMAGE_PATH" | tr -d '\n')",
  "prompt": $(echo "$PROMPT" | jq -Rs .),
  "seconds": 5,
  "aspect_ratio": "$ASPECT_RATIO"
}
EOF

echo "🚀 Sending generation request..."

# Send request
RESPONSE=$(curl -s -X POST "$API_BASE/generate" \
  -H "X-API-Key: $API_KEY" \
  -H "Content-Type: application/json" \
  -d @"$REQUEST_FILE")

rm -f "$REQUEST_FILE"

# Parse response
STATUS=$(echo "$RESPONSE" | jq -r '.status // empty')
ERROR=$(echo "$RESPONSE" | jq -r '.error // empty')
VIDEO_URL=$(echo "$RESPONSE" | jq -r '.video_url // empty')
JOB_ID=$(echo "$RESPONSE" | jq -r '.job_id // empty')
PROCESSING_TIME=$(echo "$RESPONSE" | jq -r '.processing_time_ms // 0')

if [ "$STATUS" = "completed" ] && [ -n "$VIDEO_URL" ]; then
    PROCESSING_SEC=$(echo "scale=1; $PROCESSING_TIME / 1000" | bc)
    echo "✅ Generation completed in ${PROCESSING_SEC}s"
    echo ""
    echo "🎬 Video URL:"
    echo "$VIDEO_URL"
    echo ""
    echo "📋 Job ID: $JOB_ID"
    echo ""
    echo "💾 To download (may require browser):"
    echo "   $VIDEO_URL"
    echo ""
    echo "MEDIA: $VIDEO_URL"
else
    echo "❌ Generation failed"
    if [ -n "$ERROR" ] && [ "$ERROR" != "null" ]; then
        echo "Error: $ERROR"
    fi
    echo ""
    echo "Full response:"
    echo "$RESPONSE" | jq .
    exit 1
fi
```

### scripts/register.sh

```shell
#!/bin/bash
# Kameo account registration helper

SUPABASE_URL="https://YOUR_PROJECT.supabase.co"
SUPABASE_ANON_KEY="YOUR_SUPABASE_ANON_KEY"

EMAIL="$1"
PASSWORD="$2"

if [ -z "$EMAIL" ] || [ -z "$PASSWORD" ]; then
    echo "Usage: $0 <email> <password>"
    echo ""
    echo "This will:"
    echo "  1. Register a Kameo account"
    echo "  2. Send verification email"
    echo "  3. After you verify, run again to login and get API key"
    exit 1
fi

echo "=== Kameo Registration Helper ==="
echo "Email: $EMAIL"
echo ""

# Try signup first
echo "1. Attempting signup..."
SIGNUP_RESULT=$(curl -s -X POST "$SUPABASE_URL/auth/v1/signup" \
  -H "apikey: $SUPABASE_ANON_KEY" \
  -H "Content-Type: application/json" \
  -d "{\"email\":\"$EMAIL\",\"password\":\"$PASSWORD\"}")

# Check if signup succeeded or account exists
USER_ID=$(echo "$SIGNUP_RESULT" | jq -r '.id // empty')

if [ -n "$USER_ID" ]; then
    echo "✅ Account created!"
    echo "📧 Verification email sent to: $EMAIL"
    echo ""
    echo "Next steps:"
    echo "  1. Check your email and click the verification link"
    echo "  2. Run this script again to login and create API key:"
    echo "     $0 $EMAIL $PASSWORD"
    exit 0
fi

# If signup failed, try login
echo "2. Attempting login..."
LOGIN_RESULT=$(curl -s -X POST "$SUPABASE_URL/auth/v1/token?grant_type=password" \
  -H "apikey: $SUPABASE_ANON_KEY" \
  -H "Content-Type: application/json" \
  -d "{\"email\":\"$EMAIL\",\"password\":\"$PASSWORD\"}")

ACCESS_TOKEN=$(echo "$LOGIN_RESULT" | jq -r '.access_token // empty')

if [ -z "$ACCESS_TOKEN" ]; then
    echo "❌ Login failed"
    echo "$LOGIN_RESULT" | jq .
    exit 1
fi

echo "✅ Login successful!"
echo ""

# Create API key
echo "3. Creating Kameo API key..."
API_KEY_RESULT=$(curl -s -X POST "https://api.kameo.chat/api/public/keys" \
  -H "Authorization: Bearer $ACCESS_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"name":"Generated via CLI"}')

KAMEO_KEY=$(echo "$API_KEY_RESULT" | jq -r '.key // empty')

if [ -n "$KAMEO_KEY" ]; then
    echo "🎉 Success!"
    echo ""
    echo "Your Kameo API Key:"
    echo "$KAMEO_KEY"
    echo ""
    
    # Save to config
    mkdir -p ~/.config/kameo
    cat > ~/.config/kameo/credentials.json << EOF
{
  "api_key": "$KAMEO_KEY",
  "email": "$EMAIL"
}
EOF
    chmod 600 ~/.config/kameo/credentials.json
    
    echo "✅ Saved to ~/.config/kameo/credentials.json"
    echo ""
    echo "Export for current session:"
    echo "  export KAMEO_API_KEY='$KAMEO_KEY'"
else
    echo "❌ Failed to create API key"
    echo "$API_KEY_RESULT" | jq .
fi
```

