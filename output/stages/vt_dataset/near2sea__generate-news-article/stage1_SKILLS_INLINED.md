---
name: generate_news_article
description: Generate individual Markdown articles from SerpAPI Google search results with images
homepage:
metadata: {"clawdbot":{"emoji":"📰","requires":["serpapi"]}}
---

# Generate News Article

自动从 SerpAPI Google 搜索结果生成多篇独立的 Markdown 文章。

## 功能

1. 接收搜索关键词（默认：AI助手）
2. 调用 SerpAPI Google 搜索（默认获取 5 条结果）
3. 为每条结果生成独立的 Markdown 文件
4. 自动下载缩略图到 assets 目录
5. 以时间目录结构保存文章

## 使用

```bash
# 使用默认关键词 "AI助手"
generate.sh

# 指定关键词
generate.sh "AI大模型"

# 指定关键词和结果数量
generate.sh "ChatGPT" 10
```

## 输出结构

生成的文章保存在 agent 根目录的 output 文件夹中：

```
/Users/lihaijian/.openclaw/workspace-wechat-publisher/output/
└── 2026-02-22/
    ├── 文章标题1.md
    ├── 文章标题2.md
    ├── 文章标题3.md
    ├── 文章标题4.md
    ├── 文章标题5.md
    └── assets/
        ├── image1.jpg
        ├── image2.jpg
        └── ...
```

## 文章格式

每篇 Markdown 文件包含：

```markdown
---
title: 文章标题
cover: ./assets/image.jpg
---

# 文章标题

摘要内容...

[原文链接](https://example.com/article)
```

## 特性

- ✅ 每条搜索结果生成独立文件
- ✅ 文件名使用搜索标题（自动清理特殊字符）
- ✅ 自动下载缩略图
- ✅ 支持指定文章数量
- ✅ 按日期归档

## 依赖

- SerpAPI skill（必须已安装）
- SERPAPI_API_KEY 环境变量
- Python 3（用于 JSON 解析和图片下载）

## 注意事项

- 如果搜索结果没有缩略图，cover 字段会留空
- 文件名会自动清理特殊字符
- 文章按搜索结果的序号生成
- 搜索使用 Google 搜索引擎（不是 Google News）

## [Additional Markdown]

### README.md

# Generate News Article Skill

自动从 SerpAPI Google 搜索结果生成多篇独立的 Markdown 文章。

## 功能特点

- 📰 使用 Google 搜索获取内容（不是新闻源）
- 📄 为每条结果生成独立文章
- 🖼️ 自动下载缩略图到 assets 目录
- 📅 按日期组织文章目录
- ✏️ 生成标准 Markdown 格式
- 📝 文件名使用搜索标题

## 安装

```bash
# 克隆或复制此 skill 到 skills 目录
cp -r generate_news_article ~/.openclaw/skills/
```

## 使用方法

### 基本使用（默认关键词）

```bash
generate.sh
```

### 指定关键词

```bash
generate.sh "AI大模型"
```

### 指定关键词和结果数量

```bash
generate.sh "ChatGPT" 10
```

## 输出示例

生成的文章保存在 `output/YYYY-MM-DD/` 目录下，每个搜索结果生成一个独立文件。

### Markdown 格式

每篇文章格式如下：

```markdown
---
title: OpenAI 发布新模型
cover: ./assets/abc123.jpg
---

# OpenAI 发布新模型

OpenAI 今日发布了最新的大语言模型，性能提升显著...

[原文链接](https://example.com/news1)
```

## 目录结构

**Skill 目录：**
```
generate_news_article/
├── SKILL.md              # Skill 文档
├── README.md             # 说明文档
├── _meta.json            # 元数据
├── scripts/
│   └── generate.sh       # 生成脚本
└── .clawhub/
    └── package.json      # ClawHub 配置
```

**输出目录（在 agent 根目录）：**
```
/Users/lihaijian/.openclaw/workspace-wechat-publisher/output/
└── 2026-02-22/
    ├── OpenAI_发布新模型.md
    ├── Google_DeepMind_重大突破.md
    ├── ChatGPT_新功能.md
    ├── AI_行业报告.md
    └── assets/
        ├── abc123.jpg
        ├── def456.jpg
        └── ...
```

## 依赖

- **SerpAPI skill**：必须已安装并配置
- **Python 3**：用于 JSON 解析和图片下载
- **bash**：脚本执行环境

## 配置

确保已设置 SerpAPI API key：

```bash
export SERPAPI_API_KEY=your-api-key
```

## 特性说明

### 自动图片下载

- 如果搜索结果包含缩略图，会自动下载到 `assets/` 目录
- 图片文件名自动从 URL 提取或生成
- 如果下载失败，会在控制台显示警告

### 文件名处理

- 文件名使用搜索标题
- 自动清理特殊字符（<>:"/\\|?*）
- 空格替换为下划线
- 限制最大长度为 100 字符

### 搜索引擎

使用 `serp.py google` 命令，不是 `google_news`，可以获取更广泛的内容。

## 注意事项

1. 确保 SerpAPI skill 已正确安装
2. 检查 API key 是否有效
3. 搜索结果数量受 SerpAPI 限制
4. 图片下载可能因网络或权限原因失败
5. 文章内容仅包含摘要，如需完整内容需要额外处理

## License

MIT


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "near2sea",
  "slug": "generate-news-article",
  "displayName": "Generate News Article",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771913285548,
    "commit": "https://github.com/openclaw/skills/commit/c111d10551d04e4663b9ad49383d26cb043676d2"
  },
  "history": []
}
```

### scripts/generate.sh

```shell
#!/bin/bash

# Get the script directory
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
SKILL_DIR="$(dirname "$SCRIPT_DIR")"
SERPAPI_SCRIPT="/Users/lihaijian/.openclaw/workspace-wechat-publisher/skills/serpapi/scripts/serp.py"

# Default parameters
KEYWORD="${1:-AI助手}"
NUM_RESULTS="${2:-5}"

# Current date for directory and filename
CURRENT_DATE=$(date +%Y-%m-%d)

# Output directory structure (in agent root directory)
AGENT_ROOT="/Users/lihaijian/.openclaw/workspace-wechat-publisher"
OUTPUT_DIR="$AGENT_ROOT/output/$CURRENT_DATE"
mkdir -p "$OUTPUT_DIR"

# Assets directory for cover images
ASSETS_DIR="$OUTPUT_DIR/assets"
mkdir -p "$ASSETS_DIR"

echo "📰 Generating articles..."
echo "   Keyword: $KEYWORD"
echo "   Results: $NUM_RESULTS"
echo "   Output: $OUTPUT_DIR"

# Call SerpAPI to get search results
echo ""
echo "🔍 Searching..."
if [ ! -f "$SERPAPI_SCRIPT" ]; then
    echo "❌ Error: SerpAPI script not found at $SERPAPI_SCRIPT"
    exit 1
fi

# Execute serp.py search and save to temporary file
TEMP_JSON=$(mktemp)
SERPAPI_API_KEY="9cda299d6f3c24995d727709d33fd8a2ae9b6287be51667802acb4edb7b16796" python3 "$SERPAPI_SCRIPT" google "$KEYWORD" --num "$NUM_RESULTS" > "$TEMP_JSON" 2>&1

# Check if search was successful
if grep -q '"error"' "$TEMP_JSON"; then
    echo "❌ Error in search:"
    grep '"error"' "$TEMP_JSON"
    rm -f "$TEMP_JSON"
    exit 1
fi

# Check if we have results
if ! grep -q '"organic_results"' "$TEMP_JSON"; then
    echo "⚠️  No search results found for: $KEYWORD"
    rm -f "$TEMP_JSON"
    exit 0
fi

# Parse JSON and generate individual articles
echo ""
echo "📝 Generating articles..."

# Process JSON with Python
python3 << PYTHON_SCRIPT
import json
import os
import re
import sys
import urllib.request
from urllib.parse import urlparse

# Read from environment
keyword = "$KEYWORD"
output_dir = "$OUTPUT_DIR"
assets_dir = "$ASSETS_DIR"
num_articles = int("$NUM_RESULTS")

# Read JSON from temporary file
with open("$TEMP_JSON", 'r', encoding='utf-8') as f:
    data = json.load(f)

results = data.get('organic_results', [])

# Limit to NUM_RESULTS articles
articles = results[:num_articles]

if not articles:
    print('未找到相关搜索结果。', file=sys.stderr)
    sys.exit(1)

for item in articles:
    title = item.get('title', 'No Title')
    link = item.get('link', '')
    snippet = item.get('snippet', '')

    # Get thumbnail or favicon if available
    thumbnail = item.get('thumbnail', '')
    favicon = item.get('favicon', '')

    # Clean filename from title
    # Remove special characters and limit length
    safe_title = re.sub(r'[<>:"/\\|?*]', '', title)
    safe_title = re.sub(r'\s+', '_', safe_title)
    safe_title = safe_title[:100]  # Limit to 100 characters

    # Download thumbnail or favicon if available
    cover_image = ''
    image_url = thumbnail if thumbnail else favicon
    if image_url:
        try:
            # Extract filename from URL
            parsed_url = urlparse(image_url)
            filename = os.path.basename(parsed_url.path)
            if not filename or filename == '':
                filename = f'{safe_title[:30]}_cover.png'

            # Download image
            image_path = os.path.join(assets_dir, filename)
            urllib.request.urlretrieve(image_url, image_path)
            cover_image = f'./assets/{filename}'
            print(f'📥 Downloaded image: {filename}', file=sys.stderr)
        except Exception as e:
            print(f'⚠️  Failed to download image: {e}', file=sys.stderr)

    # Create markdown file
    filename = f'{safe_title}.md'
    filepath = os.path.join(output_dir, filename)

    with open(filepath, 'w', encoding='utf-8') as f:
        f.write(f'---\n')
        f.write(f'title: {title}\n')
        if cover_image:
            f.write(f'cover: {cover_image}\n')
        f.write(f'---\n')
        f.write(f'\n')
        f.write(f'# {title}\n')
        f.write(f'\n')
        if snippet:
            f.write(f'{snippet}\n')
        f.write(f'\n')
        f.write(f'[原文链接]({link})\n')

    print(f'✅ Generated: {filename}', file=sys.stderr)

print(f'\n📊 Total articles generated: {len(articles)}', file=sys.stderr)
PYTHON_SCRIPT

# Clean up temporary file
rm -f "$TEMP_JSON"

# Check if generation was successful
if [ $? -eq 0 ]; then
    echo ""
    echo "✅ All articles generated successfully!"
    echo "📁 Directory: $OUTPUT_DIR"
    echo ""
    echo "📂 Generated files:"
    ls -lh "$OUTPUT_DIR"/*.md 2>/dev/null | awk '{print "   " $9 " (" $5 ")"}'
    echo ""
    echo "🖼️ Downloaded images:"
    ls -lh "$OUTPUT_DIR/assets/" 2>/dev/null | grep -v "^total" | awk '{print "   " $9 " (" $5 ")"}'
else
    echo "❌ Error generating articles"
    exit 1
fi
```

