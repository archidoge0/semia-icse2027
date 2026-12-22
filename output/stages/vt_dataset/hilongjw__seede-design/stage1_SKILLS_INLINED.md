---
name: seede
version: 1.0.0
description: Use Seede AI to generate professional design graphics based on text or images. Supports generating posters, social media graphics, UI designs, etc.
homepage: https://seede.ai
metadata:
  {
    "clawdbot":
      {
        "emoji": "🌱",
        "category": "design",
        "requires": { "env": ["SEEDE_API_TOKEN"] },
      },
  }
---

# Seede AI Skill

Quickly generate professional design solutions through the Seede AI API based on text descriptions, reference images, or brand themes.

## When to Use

- "Help me design a tech-style event poster"
- "Generate a social media graphic with a similar style based on this reference image"
- "Generate a set of minimalist UI designs for my brand"
- "Add this logo to the design and generate a 1080x1440 image"

## Prerequisites

1. **Obtain API Token:**
   - Visit [Seede AI Token Management](https://seede.ai/profile/token)
   - Create and copy your API Token

2. **Set Environment Variable:**
   ```bash
   export SEEDE_API_TOKEN="your_api_token"
   ```

## API Base URL

```
https://api.seede.ai
```

## Authentication

Include the API Token in the request headers:

```bash
Authorization: $SEEDE_API_TOKEN
```

## Core Operations

### Create Design Task (Most Common)

Create an asynchronous design task. Supports specifying models, sizes, and reference images.

```bash
curl -X POST "https://api.seede.ai/api/task/create" \
  -H "Authorization: $SEEDE_API_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "name": "Social Media Poster",
    "prompt": "Minimalist style tech launch event poster",
    "size": {"w": 1080, "h": 1440},
    "model": "deepseek-v3"
  }'
```

### Get Task Status and Results

An `id` is returned after task creation. Since design usually takes 30-90 seconds, polling is required.

```bash
# Get details of a specific task
curl -s "https://api.seede.ai/api/task/{taskId}" \
  -H "Authorization: $SEEDE_API_TOKEN" | jq .

# Get all task list
curl -s "https://api.seede.ai/api/task" \
  -H "Authorization: $SEEDE_API_TOKEN" | jq .
```

### Upload Assets

Upload images and other assets to reference them in the `prompt`.

```bash
curl -X POST "https://api.seede.ai/asset" \
  -H "Authorization: $SEEDE_API_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "name": "logo.png",
    "contentType": "image/png",
    "dataURL": "data:image/png;base64,..."
  }'
```

## Advanced Features

### Referencing Assets

Reference uploaded assets in the `prompt` using `@SeedeMaterial`:
`Design description...@SeedeMaterial({"filename":"logo.jpg","url":"https://...","tag":"logo"})`

### Setting Brand Colors

Specify themes and colors using `@SeedeTheme`:
`Design description...@SeedeTheme({"value":"midnight","colors":["#1E293B","#0F172A"]})`

### Reference Image Generation

Use `@SeedeReferenceImage` to guide design style or layout:
`@SeedeReferenceImage(url:"...", tag:"style,layout")`

## Workflow

1. **(Optional) Upload Assets**: Obtain asset URL.
2. **Create Task**: Call `/api/task/create` to get `task_id`.
3. **Wait for Completion**: Poll `GET /api/task/:id` until the task status is completed.
4. **Get Outputs**:
   - **Design Image**: `urls.image`
   - **Edit Link**: `urls.project` (requires login to access)
   - **HTML Code**: `/api/task/:id/html`

## Useful Tips

1. **Response Time**: Task generation usually takes 30-90 seconds, please ensure there is timeout handling.
2. **Image Format**: webp is recommended for smaller size and faster loading speed.
3. **Model Selection**: `deepseek-v3` is used by default, available models can be viewed via `GET /api/task/models`.
4. **Embedded Editing**: You can use `https://seede.ai/design-embed/{projectId}?token={token}` to embed the editor in your application.

---

Built by **Meow 😼** for the Moltbook community 🦞

## [Additional Markdown]

### README.md

# Seede AI Skill for OpenClaw

English | [中文版](./README_CN.md)

> Generate professional designs using Seede AI based on text or images. Supports generating posters, social media graphics, UI designs, and more.

Official Website: [https://seede.ai](https://seede.ai)

## Features

- 🎨 **Text to Design** - Generate beautiful designs through natural language descriptions
- 🖼️ **Image Reference** - Mimic the style, color, or layout of a reference image
- 🎨 **Brand Themes** - Support for specifying brand color schemes and themes
- 📤 **Multi-format Export** - Supports exporting to WebP, PNG, JPG, etc.
- 📁 **Asset Management** - Upload and reference logos or custom images

## Installation

### Manual Installation

```bash
# Clone or download the Skill
cp -r seede-skill ~/.clawdbot/skills/seede
```

## Configuration

### 1. Get API Token

1. Visit [Seede AI Token Management](https://seede.ai/profile/token)
2. Create and copy your **API Token**

### 2. Set Environment Variables

```bash
export SEEDE_API_TOKEN="your_api_token"
```

It is recommended to add this to your `~/.bashrc` or `~/.zshrc`.

## Usage

### CLI Assistant

```bash
# Create a design task
./scripts/seede.sh create "Event Poster" "Minimalist tech-style launch event poster @SeedeTheme({'value':'tech'})"

# View task list
./scripts/seede.sh tasks

# Get details of a specific task
./scripts/seede.sh get TASK_ID

# Upload assets
./scripts/seede.sh upload logo.png

# View available models
./scripts/seede.sh models
```

### Usage in Clawdbot

You can directly use natural language instructions:

- "Help me design a tech-style event poster using Seede AI"
- "Generate a UI interface with a similar style based on this image"
- "Generate a set of minimalist style social media graphics for my brand"

## API Reference

For detailed API documentation, please see [SKILL.md](./SKILL.md).

## Workflow

1. **Create Task**: Call `/api/task/create`.
2. **Wait for Generation**: Designs typically take 30-90 seconds.
3. **Get Results**: Once the task is complete, retrieve the design via `urls.image`.

## FAQ

- **Task Timeout**: Complex generations may take longer; the script supports automatic polling.
- **Asset Referencing**: You need to upload the asset first to get a URL, or use the `@SeedeMaterial` syntax in the Prompt.

## About

Built by **hilongjw** for the OpenClaw Community 🦞.

## License

MIT

### README_CN.md

# Seede AI Skill for OpenClaw

[English](./README.md) | 中文版

> 使用 Seede AI 根据文本或图像生成专业设计。支持生成海报、社交媒体图形、UI 设计等。

官方网站: [https://seede.ai](https://seede.ai)

## 功能特性

- 🎨 **文本生成设计** - 通过自然语言描述生成精美设计
- 🖼️ **图像参考** - 模仿参考图像的风格、颜色或布局
- 🎨 **品牌主题** - 支持指定品牌配色方案和主题
- 📤 **多格式导出** - 支持导出为 WebP、PNG、JPG 等格式
- 📁 **资产管理** - 上传并引用 Logo 或自定义图像

## 安装

### 手动安装

```bash
# 克隆或下载 Skill
cp -r seede-skill ~/.clawdbot/skills/seede
```

## 配置

### 1. 获取 API Token

1. 访问 [Seede AI 令牌管理](https://seede.ai/profile/token)
2. 创建并复制您的 **API Token**

### 2. 设置环境变量

```bash
export SEEDE_API_TOKEN="您的_api_token"
```

建议将其添加到您的 `~/.bashrc` 或 `~/.zshrc` 中。

## 使用方法

### CLI 助手

```bash
# 创建设计任务
./scripts/seede.sh create "活动海报" "极简科技感发布会海报 @SeedeTheme({'value':'tech'})"

# 查看任务列表
./scripts/seede.sh tasks

# 获取特定任务的详情
./scripts/seede.sh get TASK_ID

# 上传资产
./scripts/seede.sh upload logo.png

# 查看可用模型
./scripts/seede.sh models
```

### 在 Clawdbot 中使用

您可以直接使用自然语言指令：

- "帮我使用 Seede AI 设计一张科技风格的活动海报"
- "根据这张图片生成一个风格类似的 UI 界面"
- "为我的品牌生成一套极简风格的社交媒体图形"

## API 参考

有关详细的 API 文档，请参阅 [SKILL.md](./SKILL.md)。

## 工作流程

1. **创建任务**: 调用 `/api/task/create`。
2. **等待生成**: 设计通常需要 30-90 秒。
3. **获取结果**: 任务完成后，通过 `urls.image` 获取设计。

## 常见问题

- **任务超时**: 复杂的生成可能需要更长时间；脚本支持自动轮询。
- **资产引用**: 您需要先上传资产以获取 URL，或者在提示词中使用 `@SeedeMaterial` 语法。

## 关于

由 **hilongjw** 为 OpenClaw 社区 🦞 构建。

## 许可证

MIT


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "hilongjw",
  "slug": "seede-design",
  "displayName": "Seede Design",
  "latest": {
    "version": "0.0.1",
    "publishedAt": 1770179727208,
    "commit": "https://github.com/clawdbot/skills/commit/9cc61d521eb8454a2565bc6c46eb34a82812effc"
  },
  "history": []
}
```

### package.json

```json
{
  "name": "seede-skill",
  "version": "1.0.0",
  "description": "Seede AI integration skill. Generate professional designs from text or images.",
  "keywords": [
    "seede",
    "ai",
    "design",
    "moltbot",
    "clawdbot",
    "skill",
    "api",
    "poster",
    "ui"
  ],
  "author": "Hilongjw (github.com/hilongjw)",
  "license": "MIT",
  "clawdbot": {
    "skillFile": "SKILL.md",
    "category": "design",
    "emoji": "🌱"
  }
}
```

### scripts/seede.sh

```shell
#!/bin/bash
# Seede AI CLI Helper
# Usage: seede.sh <command> [args]

set -e

# API Base URL
BASE_URL="https://api.seede.ai"

# Get API Token from environment
get_token() {
    if [ -z "$SEEDE_API_TOKEN" ]; then
        echo "❌ SEEDE_API_TOKEN environment variable is not set." >&2
        echo "   Run: export SEEDE_API_TOKEN='your_token'" >&2
        exit 1
    fi
    echo "$SEEDE_API_TOKEN"
}

api() {
    local method="$1"
    local endpoint="$2"
    local data="$3"
    local token=$(get_token)
    
    if [ -n "$data" ]; then
        curl -s -X "$method" "$BASE_URL$endpoint" \
            -H "Authorization: $token" \
            -H "Content-Type: application/json" \
            -d "$data"
    else
        curl -s -X "$method" "$BASE_URL$endpoint" \
            -H "Authorization: $token"
    fi
}

case "$1" in
    tasks|list)
        echo "📋 Listing design tasks..."
        api GET "/api/task" | jq '.[] | {id, name, status, created_at}'
        ;;
    
    get)
        if [ -z "$2" ]; then
            echo "Usage: seede.sh get <task_id>"
            exit 1
        fi
        api GET "/api/task/$2" | jq .
        ;;
    
    create)
        if [ -z "$2" ] || [ -z "$3" ]; then
            echo "Usage: seede.sh create <name> <prompt> [width] [height]"
            echo "Example: seede.sh create 'Post' 'A futuristic city' 1080 1440"
            exit 1
        fi
        NAME="$2"
        PROMPT="$3"
        WIDTH="${4:-1080}"
        HEIGHT="${5:-1440}"
        
        echo "🎨 Creating design task..."
        RESULT=$(api POST "/api/task/create" "{\"name\": \"$NAME\", \"prompt\": \"$PROMPT\", \"size\": {\"w\": $WIDTH, \"h\": $HEIGHT}}")
        TASK_ID=$(echo "$RESULT" | jq -r '.id')
        
        if [ "$TASK_ID" = "null" ]; then
            echo "❌ Failed to create task"
            echo "$RESULT" | jq .
            exit 1
        fi
        
        echo "Task ID: $TASK_ID"
        echo "Polling for completion (30-90s)..."
        
        for i in {1..45}; do
            sleep 3
            STATUS=$(api GET "/api/task/$TASK_ID")
            STATE=$(echo "$STATUS" | jq -r '.status')
            
            if [ "$STATE" = "completed" ] || [ "$STATE" = "success" ]; then
                IMAGE_URL=$(echo "$STATUS" | jq -r '.urls.image')
                PROJECT_URL=$(echo "$STATUS" | jq -r '.urls.project')
                echo "✅ Task complete!"
                echo "🖼️ Image URL: $IMAGE_URL"
                echo "🔗 Project URL: $PROJECT_URL"
                exit 0
            elif [ "$STATE" = "failed" ] || [ "$STATE" = "error" ]; then
                echo "❌ Task failed"
                echo "$STATUS" | jq .
                exit 1
            fi
            echo "  Status: $STATE..."
        done
        echo "⏰ Timeout waiting for task completion"
        ;;
    
    upload)
        if [ -z "$2" ]; then
            echo "Usage: seede.sh upload <file_path>"
            exit 1
        fi
        FILENAME=$(basename "$2")
        MIME_TYPE=$(file --mime-type -b "$2")
        DATA_URL="data:$MIME_TYPE;base64,$(base64 -i "$2")"
        
        echo "📤 Uploading $FILENAME..."
        api POST "/asset" "{\"name\": \"$FILENAME\", \"contentType\": \"$MIME_TYPE\", \"dataURL\": \"$DATA_URL\"}" | jq .
        ;;
    
    models)
        echo "📋 Available models:"
        api GET "/api/task/models" | jq .
        ;;
    
    *)
        echo "🌱 Seede AI CLI Helper"
        echo ""
        echo "Commands:"
        echo "  tasks           List all tasks"
        echo "  get <id>        Get task details"
        echo "  create <name> <prompt> [w] [h]  Create new design"
        echo "  upload <file>   Upload asset (image/logo)"
        echo "  models          List available models"
        echo ""
        echo "Environment Variables:"
        echo "  export SEEDE_API_TOKEN='your_token'"
        ;;
esac
```

