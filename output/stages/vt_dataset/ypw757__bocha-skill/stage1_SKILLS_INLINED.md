---
name: bocha-search
description: Search the web using Bocha AI Search API (博查AI搜索) - a Chinese search engine optimized for Chinese content. Requires BOCHA_API_KEY. Supports web pages, images, and news with high-quality summaries.
metadata: {"openclaw":{"emoji":"🔍","requires":{"bins":["node"]},"primaryEnv":"BOCHA_API_KEY"}}
---

# Bocha Search Skill for OpenClaw

🔍 **博查AI搜索** - 专为中文内容优化的智能搜索工具

## Overview

This skill provides web search capabilities through the Bocha AI Search API (博查AI搜索). It's particularly effective for:
- ✅ Chinese language searches (中文搜索)
- ✅ Domestic Chinese content (国内内容)
- ✅ News and current events (新闻资讯)
- ✅ Encyclopedia and knowledge queries (百科知识)
- ✅ High-quality AI-generated summaries (AI智能摘要)

## Requirements

- **API Key**: You need a Bocha API key from https://open.bocha.cn/
- **Node.js**: Required to run the search script
- **Environment Variable**: Set `BOCHA_API_KEY` or configure via OpenClaw settings

## Configuration

### Step 1: Get API Key

1. Visit [博查AI开放平台](https://open.bocha.cn/)
2. Register an account (注册账号)
3. Create an application and get your API KEY
4. Recharge if needed (充值以获得搜索额度)

### Step 2: Configure OpenClaw

Add to `~/.openclaw/openclaw.json`:

```json
{
  "skills": {
    "entries": {
      "bocha-search": {
        "enabled": true,
        "apiKey": "your-bocha-api-key-here",
        "env": {
          "BOCHA_API_KEY": "your-bocha-api-key-here"
        }
      }
    }
  }
}
```

Or set environment variable:
```bash
export BOCHA_API_KEY="your-bocha-api-key-here"
```

## Usage

Once configured, you can use this skill by asking in Chinese or English:

```
"搜索北京今天的天气"
"用博查查找人工智能的最新进展"
"bocha search: 量子计算发展趋势"
"查找特朗普的最新新闻"
```

The skill will automatically route Chinese queries or explicit "bocha" / "博查" / "search" requests to this search provider.

## Features

| Feature | Description |
|---------|-------------|
| **Chinese Optimized** | Better results for Chinese language queries |
| **High-Quality Summaries** | AI-generated article summaries (when `summary: true`) |
| **Multi-Modal** | Returns web pages, images, and related content |
| **Time Filtering** | Filter results by time range (day/week/month/year) |
| **Fast Response** | Typically returns results within 1-2 seconds |
| **Rich Metadata** | Includes publish date, site name, favicon, etc. |

## API Parameters

When calling the underlying tool directly:

| Parameter | Type | Required | Default | Description |
|-----------|------|----------|---------|-------------|
| `query` | string | ✅ Yes | - | Search query (supports Chinese and English) |
| `count` | number | No | 10 | Number of results (1-50) |
| `freshness` | string | No | "noLimit" | Time filter: "oneDay", "oneWeek", "oneMonth", "oneYear", "noLimit" |
| `summary` | boolean | No | true | Whether to include AI-generated summaries |

### Example Tool Call

```javascript
// Search for recent AI news in Chinese
{
  "query": "人工智能最新进展",
  "count": 10,
  "freshness": "oneWeek",
  "summary": true
}

// Search for Trump news
{
  "query": "特朗普 Trump 最新新闻",
  "count": 5,
  "freshness": "oneDay"
}
```

## Response Format

The API returns structured data including:

- **Web Pages**: Title, URL, snippet, summary, site name, publish date
- **Images**: Thumbnail URL, full image URL, dimensions
- **Total Matches**: Estimated total number of matching results
- **Related Queries**: Suggested related search terms

### Sample Response Structure

```json
{
  "_type": "SearchResponse",
  "queryContext": {
    "originalQuery": "search term"
  },
  "webPages": {
    "totalEstimatedMatches": 1908646,
    "value": [
      {
        "name": "Article Title",
        "url": "https://example.com/article",
        "snippet": "Short description...",
        "summary": "Full AI-generated summary...",
        "siteName": "Example Site",
        "datePublished": "2026-01-30T07:19:14+08:00"
      }
    ]
  },
  "images": {
    "value": [...]
  }
}
```

## Error Handling

Common errors and solutions:

| Error | Cause | Solution |
|-------|-------|----------|
| `BOCHA_API_KEY is required` | API key not configured | Add API key to config or environment |
| `Invalid API KEY` | Wrong API key | Check your API key at https://open.bocha.cn/ |
| `Insufficient balance` | Out of credits | Recharge your account |
| `Rate limit exceeded` | Too many requests | Wait before making more requests |

## Pricing

- Visit https://open.bocha.cn/pricing for current pricing
- New users typically get free credits to start
- Pay-as-you-go based on search volume

## Technical Details

### API Endpoint
- **URL**: `https://api.bocha.cn/v1/web-search`
- **Method**: POST
- **Auth**: Bearer token in Authorization header

### Script Location
```
skills/bocha-search/
├── SKILL.md              # This file
├── README.md             # Full documentation
├── LICENSE               # MIT License
└── scripts/
    ├── package.json      # Node.js config
    ├── tool.json         # OpenClaw tool definition
    └── bocha_search.js   # Main search script ⬅️ Entry point
```

## Comparison with Other Search Tools

| Feature | Bocha Search | Brave Search | Perplexity |
|---------|--------------|--------------|------------|
| Chinese Content | ⭐⭐⭐ Excellent | ⭐⭐ Good | ⭐⭐ Good |
| Speed | ⭐⭐⭐ Fast | ⭐⭐⭐ Fast | ⭐⭐ Moderate |
| Summaries | ⭐⭐⭐ AI-powered | ❌ No | ⭐⭐⭐ AI-powered |
| Images | ⭐⭐⭐ Included | ⭐⭐ Separate | ⭐ Limited |
| Pricing | 💰 Affordable | 🆓 Free tier | 💰 Moderate |

## Best Practices

1. **Use Chinese queries** for better Chinese content results
2. **Enable summaries** (`summary: true`) for better context
3. **Set appropriate freshness** based on your needs:
   - Breaking news: `"oneDay"`
   - Recent developments: `"oneWeek"`
   - General research: `"noLimit"`
4. **Start with count=10**, increase if needed (max 50)
5. **Handle rate limits gracefully** in production use

## Troubleshooting

### No results returned
- Try different keywords or synonyms
- Remove time restrictions (`freshness: "noLimit"`)
- Check if your query is too specific

### Slow response
- Reduce `count` parameter
- Disable summaries if not needed (`summary: false`)
- Check network connectivity to `api.bocha.cn`

### API errors
- Verify API key is correct and active
- Check account balance at https://open.bocha.cn/
- Ensure you're not exceeding rate limits

## Links

- 🔗 [博查AI开放平台](https://open.bocha.cn/)
- 🔗 [API Documentation](https://bocha-ai.feishu.cn/wiki/RXEOw02rFiwzGSkd9mUcqoeAnNK)
- 🔗 [OpenClaw Docs](https://docs.openclaw.ai)
- 🔗 [ClawdHub](https://clawdhub.com)

## License

MIT License - See LICENSE file for details

---

**Note**: This skill is specifically designed for OpenClaw and uses the official Bocha AI Search API. It is not affiliated with or endorsed by Bocha AI.

## [Additional Markdown]

### PUBLISH.md

# 发布指南 - Bocha Search Skill

本文档介绍如何将 bocha-search skill 发布到 ClawdHub，供其他 OpenClaw 用户使用。

## 📦 发布前准备

### 1. 确保文件完整

检查以下文件是否都存在：

```bash
bocha-search/
├── SKILL.md              # ✅ 技能定义（必需）
├── README.md             # ✅ 使用说明（推荐）
├── LICENSE               # ✅ MIT 许可证（推荐）
├── PUBLISH.md            # ✅ 本文件
└── scripts/              # ✅ 脚本目录
    ├── package.json      # ✅ Node.js 配置
    ├── tool.json         # ✅ 工具定义
    └── bocha_search.js   # ✅ 主脚本
```

### 2. 测试功能

在发布前，确保 skill 能正常工作：

```bash
# 设置 API Key
export BOCHA_API_KEY="sk-a2f0234180684fe0adcf6302c6027040"

# 测试搜索
cd scripts
echo '{"query": "测试", "count": 3}' | node bocha_search.js
```

### 3. 更新版本号

在 `package.json` 中更新版本号：

```json
{
  "name": "bocha-search-tool",
  "version": "1.0.0",  // ← 更新这里
  ...
}
```

## 🚀 发布步骤

### 方法一：使用 ClawdHub CLI（推荐）

#### Step 1: 安装 ClawdHub CLI

```bash
npm install -g clawdhub
```

#### Step 2: 登录 ClawdHub

```bash
clawdhub login
```

这将打开浏览器让你登录。如果无法使用浏览器，可以使用 token：

```bash
clawdhub login --token "your-api-token"
```

#### Step 3: 发布 Skill

进入 skill 目录并发布：

```bash
cd ~/.openclaw/workspace/skills/bocha-search

clawdhub publish . \
  --slug bocha-search \
  --name "Bocha Search" \
  --version 1.0.0 \
  --changelog "Initial release: Bocha AI Search integration for OpenClaw" \
  --tags "search,chinese,bocha,web,ai-search,news"
```

参数说明：
- `--slug`: 唯一标识符，用户将用此名称安装
- `--name`: 显示名称
- `--version`: 遵循语义化版本 (semver)
- `--changelog`: 版本更新说明
- `--tags`: 逗号分隔的标签，帮助用户发现

#### Step 4: 验证发布

发布后，可以在 ClawdHub 上查看：

```bash
# 搜索你的 skill
clawdhub search bocha

# 查看详情
clawdhub info bocha-search
```

### 方法二：手动打包上传

如果不想使用 CLI，可以手动打包：

#### Step 1: 创建压缩包

```bash
cd ~/.openclaw/workspace/skills

# 创建 zip 文件（排除不需要的文件）
zip -r bocha-search-v1.0.0.zip bocha-search \
  -x "*/node_modules/*" \
  -x "*/.git/*" \
  -x "*/test/*"
```

#### Step 2: 上传到 ClawdHub

1. 访问 https://clawdhub.com
2. 登录你的账号
3. 点击 "Publish New Skill"
4. 填写表单并上传 zip 文件
5. 提交审核

## 🔄 更新版本

当需要修复 bug 或添加功能时：

### 1. 修改代码

更新脚本或文档。

### 2. 更新版本号

在 `package.json` 中增加版本号：

```json
{
  "version": "1.0.1"  // 或 1.1.0, 2.0.0 等
}
```

### 3. 发布新版本

```bash
cd ~/.openclaw/workspace/skills/bocha-search

clawdhub publish . \
  --slug bocha-search \
  --version 1.0.1 \
  --changelog "Fixed XXX bug, improved YYY feature"
```

## 📋 最佳实践

### 版本号规范

使用 [语义化版本](https://semver.org/lang/zh-CN/)：

- **MAJOR** (主版本): 不兼容的 API 修改（如 1.0.0 → 2.0.0）
- **MINOR** (次版本): 向下兼容的功能新增（如 1.0.0 → 1.1.0）
- **PATCH** (修订号): 向下兼容的问题修正（如 1.0.0 → 1.0.1）

### Changelog 写法

好的 changelog 示例：

```
v1.0.1 (2026-02-04)
- Fixed: 修复了 API 响应解析错误
- Improved: 优化了中文搜索结果的格式化
- Added: 支持图片结果显示

v1.0.0 (2026-02-03)
- Initial release
- 支持博查AI搜索API
- 支持网页、图片搜索
- 支持时间筛选和摘要生成
```

### 标签选择

选择合适的标签帮助用户发现：

- **必需**: `search` (搜索类)
- **推荐**: `chinese` (中文), `web` (网页)
- **可选**: `news` (新闻), `ai` (AI), `tools` (工具)

## 🔒 安全注意事项

### API Key 处理

- ❌ **永远不要**在代码中硬编码 API key
- ✅ 使用环境变量或配置文件
- ✅ 在文档中明确说明用户需要提供自己的 API key

### 敏感信息检查

发布前检查是否意外包含：

```bash
# 检查是否包含敏感信息
grep -r "sk-" . --include="*.js" --include="*.json" --include="*.md"
grep -r "password" . --include="*.js" --include="*.json"
grep -r "apiKey" . --include="*.js" --include="*.json"
```

## 📊 发布后维护

### 监控使用情况

在 ClawdHub 后台可以查看：
- 安装次数
- 用户评分
- 问题反馈

### 回应用户反馈

- 及时回复 Issues
- 定期更新依赖
- 保持文档最新

### 推广你的 Skill

- 在社交媒体分享
- 在 OpenClaw 社区论坛发帖
- 写博客文章介绍使用方法

## 🆘 常见问题

### Q: 发布失败怎么办？

检查以下几点：
1. 是否已登录 `clawdhub whoami`
2. SKILL.md 是否有正确的 YAML frontmatter
3. 版本号是否符合 semver 规范
4. 文件是否完整

### Q: 如何删除已发布的版本？

联系 ClawdHub 管理员或使用：

```bash
clawdhub delete bocha-search --version 1.0.0 --yes
```

### Q: 可以设置为私有吗？

目前 ClawdHub 只支持公开 skills。如需私有使用，建议：
- 直接分享 git 仓库链接
- 使用本地路径安装

## 📞 获取帮助

- **ClawdHub 文档**: https://docs.clawdhub.com
- **OpenClaw 文档**: https://docs.openclaw.ai/tools/clawdhub
- **社区论坛**: https://discord.gg/clawd
- **GitHub Issues**: https://github.com/openclaw/openclaw/issues

---

祝发布顺利！🎉

### QUICK_PUBLISH.md

# 快速发布指南

由于当前环境限制，请在你的本地机器上执行以下步骤来发布 skill。

## 方法一：使用发布脚本（推荐）

### 1. 复制 skill 到本地

首先，将整个 `bocha-search` 文件夹复制到你的本地机器。

### 2. 运行发布脚本

```bash
cd bocha-search
chmod +x publish.sh
./publish.sh
```

脚本会引导你完成：
- ✅ 安装 clawdhub CLI（如未安装）
- ✅ 登录 ClawdHub
- ✅ 输入版本号和更新说明
- ✅ 自动发布

## 方法二：手动命令发布

### 1. 安装 ClawdHub CLI

```bash
npm install -g clawdhub
```

### 2. 登录

**方式 A - 浏览器登录（推荐）:**
```bash
clawdhub login
```

**方式 B - Token 登录:**
```bash
# 访问 https://clawdhub.com → Settings → API Tokens 获取 token
clawdhub login --token "your-api-token-here"
```

### 3. 进入 skill 目录

```bash
cd /path/to/bocha-search
```

### 4. 发布

```bash
clawdhub publish . \
  --slug bocha-search \
  --name "Bocha Search" \
  --version 1.0.0 \
  --changelog "Initial release: Bocha AI Search integration for OpenClaw with Chinese content optimization" \
  --tags "search,chinese,bocha,web,ai-search,news,中文搜索"
```

## 方法三：打包后网页上传

### 1. 创建 zip 文件

```bash
cd /path/to/parent/directory

# 排除不需要的文件
zip -r bocha-search-v1.0.0.zip bocha-search \
  -x "*/node_modules/*" \
  -x "*/.git/*" \
  -x "*/test/*" \
  -x "*.log"
```

### 2. 网页上传

1. 访问 https://clawdhub.com
2. 登录账号
3. 点击 "Publish New Skill" 或 "发布新技能"
4. 填写信息：
   - **Slug**: `bocha-search`
   - **Name**: `Bocha Search`
   - **Version**: `1.0.0`
   - **Description**: `Search the web using Bocha AI Search API - optimized for Chinese content`
   - **Tags**: `search, chinese, bocha, web, ai-search`
5. 上传 `bocha-search-v1.0.0.zip` 文件
6. 提交审核

## 发布信息模板

你可以直接复制以下信息：

**Skill 名称**: Bocha Search

**Slug**: bocha-search

**版本**: 1.0.0

**描述**: 
```
🔍 博查AI搜索 - 专为 OpenClaw 设计的中文搜索引擎

功能特点:
• 针对中文内容优化的搜索结果
• AI智能摘要生成
• 支持网页、图片搜索
• 时间范围筛选 (一天/一周/一月/一年)
• 返回结构化数据，包含标题、URL、摘要、发布时间等

使用方法:
1. 从 https://open.bocha.cn/ 获取 API Key
2. 配置 BOCHA_API_KEY 环境变量
3. 直接使用自然语言搜索，例如:"搜索人工智能最新进展"

需要用户自行提供 Bocha API Key。
```

**标签**: `search, chinese, bocha, web, ai-search, news, 中文搜索`

## 验证发布

发布后可以通过以下方式验证：

```bash
# 搜索你的 skill
clawdhub search bocha

# 查看详情
clawdhub info bocha-search

# 测试安装（在另一个目录）
mkdir test-install && cd test-install
clawdhub install bocha-search
```

## 更新版本

当需要更新时，修改代码后执行：

```bash
cd bocha-search

# 更新版本号（遵循 semver）
# 1.0.0 → 1.0.1 (修复bug)
# 1.0.0 → 1.1.0 (新增功能)
# 1.0.0 → 2.0.0 (不兼容改动)

clawdhub publish . \
  --slug bocha-search \
  --version 1.0.1 \
  --changelog "Fixed XXX bug, improved YYY feature"
```

## 常见问题

### Q: 提示 "Not logged in"
A: 先运行 `clawdhub login` 登录

### Q: 提示 "Skill slug already exists"
A: 该名称已被占用，尝试更换 slug，如 `bocha-search-cn`

### Q: 上传失败
A: 检查：
- SKILL.md 是否存在且格式正确
- 文件是否完整
- 网络连接是否正常

### Q: 如何删除已发布的 skill?
A: 联系 ClawdHub 管理员或使用：
```bash
clawdhub delete bocha-search --yes
```

## 需要帮助?

- 📖 [ClawdHub 文档](https://docs.clawdhub.com)
- 💬 [OpenClaw Discord](https://discord.gg/clawd)
- 🐛 [GitHub Issues](https://github.com/openclaw/openclaw/issues)

---

祝你发布顺利！🎉

### README.md

# Bocha Search Skill for OpenClaw

🔍 博查AI搜索技能 - 专为 OpenClaw 设计的智能搜索工具

## 功能特点

- ✅ **中文优化**: 针对中文搜索内容特别优化
- ✅ **简单易用**: 仅需提供 API Key 和搜索语句
- ✅ **快速响应**: 通常 1-2 秒内返回结果
- ✅ **灵活配置**: 支持环境变量或配置文件设置

## 安装方法

### 方法一：直接克隆到工作区（推荐）

```bash
# 进入你的 OpenClaw 工作区
cd ~/.openclaw/workspace/skills

# 克隆 skill
git clone https://github.com/your-username/bocha-search-skill.git bocha-search

# 或者手动复制本文件夹到 ~/.openclaw/workspace/skills/bocha-search/
```

### 方法二：使用 ClawdHub 安装（发布后）

```bash
# 安装 clawdhub CLI
npm install -g clawdhub

# 搜索并安装
clawdhub search bocha
clawdhub install bocha-search
```

## 配置

### 获取 API Key

1. 访问 [博查AI官网](https://bocha-ai.com/)
2. 注册账号并创建应用
3. 获取 API Key

### 配置方式一：环境变量（推荐）

```bash
export BOCHA_API_KEY="your-api-key-here"
```

添加到 `~/.bashrc` 或 `~/.zshrc` 使其永久生效。

### 配置方式二：OpenClaw 配置文件

编辑 `~/.openclaw/openclaw.json`：

```json
{
  "skills": {
    "entries": {
      "bocha-search": {
        "enabled": true,
        "apiKey": "your-api-key-here",
        "env": {
          "BOCHA_API_KEY": "your-api-key-here"
        }
      }
    }
  }
}
```

## 使用方法

配置完成后，在 OpenClaw 中直接使用：

```
"搜索北京今天的天气"
"用博查查一下量子计算的最新进展"
"bocha search: 人工智能发展趋势"
```

## 参数说明

| 参数 | 类型 | 必填 | 默认值 | 说明 |
|------|------|------|--------|------|
| query | string | 是 | - | 搜索关键词（支持中英文） |
| count | number | 否 | 10 | 返回结果数量（1-50） |
| freshness | string | 否 | noLimit | 时间筛选：oneDay, oneWeek, oneMonth, oneYear, noLimit |

## 技术实现

### 项目结构

```
bocha-search/
├── SKILL.md              # Skill 定义文件（必需）
├── README.md             # 说明文档
└── scripts/
    ├── package.json      # Node.js 项目配置
    ├── tool.json         # OpenClaw 工具定义
    └── bocha_search.js   # 核心搜索脚本
```

### API 调用流程

1. 用户输入搜索请求
2. OpenClaw 识别并路由到 bocha-search skill
3. 脚本读取 `BOCHA_API_KEY` 环境变量
4. 调用博查 API: `POST https://api.bocha-ai.com/v1/web-search`
5. 格式化结果为 Markdown 输出

## 发布到 ClawdHub

如果你想让更多人使用这个 skill，可以发布到 [ClawdHub](https://clawdhub.com)：

### 步骤 1：准备发布

确保包含以下文件：
- ✅ `SKILL.md` - 带有 YAML frontmatter 的技能定义
- ✅ `README.md` - 使用说明
- ✅ `scripts/` - 可执行脚本

### 步骤 2：登录 ClawdHub

```bash
# 安装 clawdhub CLI
npm install -g clawdhub

# 登录
clawdhub login
```

### 步骤 3：发布

```bash
# 进入 skill 目录
cd ~/.openclaw/workspace/skills/bocha-search

# 发布到 ClawdHub
clawdhub publish . \
  --slug bocha-search \
  --name "Bocha Search" \
  --version 1.0.0 \
  --tags "search,chinese,web,bocha,latest"
```

### 步骤 4：更新版本

当需要更新时：

```bash
# 修改代码后，更新版本号
clawdhub publish . \
  --slug bocha-search \
  --version 1.0.1 \
  --changelog "修复了 XXX 问题"
```

## 开发调试

### 本地测试脚本

```bash
# 设置 API Key
export BOCHA_API_KEY="your-key"

# 测试搜索
cd scripts
echo '{"query": "人工智能", "count": 5}' | node bocha_search.js

# 或者直接传参
node bocha_search.js '{"query": "北京天气", "freshness": "oneDay"}'
```

### 检查 Skill 状态

```bash
openclaw skills info bocha-search
```

## 故障排除

### 问题：API Key 错误

**症状**: 提示 `BOCHA_API_KEY environment variable is required`

**解决**:
1. 确认已正确设置环境变量：`echo $BOCHA_API_KEY`
2. 检查 OpenClaw 配置：`cat ~/.openclaw/openclaw.json | grep bocha`
3. 重启 OpenClaw 会话以加载新配置

### 问题：搜索结果为空

**症状**: 返回 "未找到相关结果"

**解决**:
1. 尝试更换关键词
2. 调整 `freshness` 参数扩大时间范围
3. 增加 `count` 参数获取更多结果

### 问题：网络连接失败

**症状**: 提示连接超时或无法访问 API

**解决**:
1. 检查网络连接
2. 确认 API 端点可访问：`curl https://api.bocha-ai.com/v1/web-search`
3. 检查防火墙设置

## 许可证

MIT License - 详见 LICENSE 文件

## 贡献

欢迎提交 Issue 和 Pull Request！

## 相关链接

- [博查AI官网](https://bocha-ai.com/)
- [OpenClaw 文档](https://docs.openclaw.ai)
- [ClawdHub](https://clawdhub.com)
- [smart-search-skill](https://github.com/QLBQLB/smart-search-skill) - 智能路由搜索技能


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "ypw757",
  "slug": "bocha-skill",
  "displayName": "bocha-skill",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770181917480,
    "commit": "https://github.com/clawdbot/skills/commit/a73a131b07b8033d6f3f3a92e44a9f955a54efca"
  },
  "history": []
}
```

### publish.sh

```shell
#!/bin/bash

# Bocha Search Skill 发布脚本
# 使用方法: ./publish.sh

set -e

echo "🚀 开始发布 Bocha Search Skill 到 ClawdHub..."
echo ""

# 颜色定义
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

# 检查 clawdhub 是否安装
if ! command -v clawdhub &> /dev/null; then
    echo -e "${YELLOW}⚠️  clawdhub CLI 未安装，正在安装...${NC}"
    npm install -g clawdhub
fi

# 检查是否已登录
echo -e "${BLUE}🔍 检查登录状态...${NC}"
if ! clawdhub whoami &> /dev/null; then
    echo -e "${YELLOW}⚠️  未登录到 ClawdHub${NC}"
    echo ""
    echo "请选择登录方式:"
    echo "1. 浏览器登录 (推荐)"
    echo "2. 使用 API Token 登录"
    echo ""
    read -p "请输入选项 (1 或 2): " choice
    
    if [ "$choice" = "1" ]; then
        echo -e "${BLUE}🌐 正在打开浏览器登录...${NC}"
        clawdhub login
    elif [ "$choice" = "2" ]; then
        echo ""
        echo "获取 API Token 步骤:"
        echo "1. 访问 https://clawdhub.com"
        echo "2. 登录你的账号"
        echo "3. 进入 Settings > API Tokens"
        echo "4. 创建新的 Token"
        echo ""
        read -p "请输入你的 API Token: " token
        clawdhub login --token "$token"
    else
        echo -e "${RED}❌ 无效选项${NC}"
        exit 1
    fi
fi

echo -e "${GREEN}✅ 已登录到 ClawdHub${NC}"
echo ""

# 获取当前版本
CURRENT_VERSION=$(grep -o '"version": "[^"]*"' scripts/package.json | cut -d'"' -f4)
echo -e "${BLUE}📦 当前版本: $CURRENT_VERSION${NC}"
echo ""

# 询问版本号
read -p "请输入新版本号 (直接回车使用 $CURRENT_VERSION): " new_version
VERSION=${new_version:-$CURRENT_VERSION}

# 询问更新说明
echo ""
read -p "请输入版本更新说明: " changelog

if [ -z "$changelog" ]; then
    changelog="Update version $VERSION"
fi

# 确认发布
echo ""
echo -e "${YELLOW}📋 发布信息确认:${NC}"
echo "  Skill 名称: Bocha Search"
echo "  Slug: bocha-search"
echo "  版本: $VERSION"
echo "  更新说明: $changelog"
echo ""
read -p "确认发布? (y/N): " confirm

if [ "$confirm" != "y" ] && [ "$confirm" != "Y" ]; then
    echo -e "${RED}❌ 发布已取消${NC}"
    exit 0
fi

# 执行发布
echo ""
echo -e "${BLUE}🚀 正在发布...${NC}"
echo ""

clawdhub publish . \
    --slug bocha-search \
    --name "Bocha Search" \
    --version "$VERSION" \
    --changelog "$changelog" \
    --tags "search,chinese,bocha,web,ai-search,news,中文搜索"

echo ""
echo -e "${GREEN}✅ 发布成功!${NC}"
echo ""
echo "你可以在以下地址查看:"
echo "  https://clawdhub.com/skill/bocha-search"
echo ""
echo "其他用户现在可以通过以下命令安装:"
echo "  clawdhub install bocha-search"
echo ""
```

### scripts/bocha_search.js

```javascript
#!/usr/bin/env node

/**
 * Bocha AI Search Tool for OpenClaw
 * 
 * Usage:
 *   BOCHA_API_KEY=your_key node bocha_search.js '{"query": "search term", "count": 10}'
 *   echo '{"query": "search term"}' | BOCHA_API_KEY=your_key node bocha_search.js
 */

const https = require('https');
const http = require('http');
const { URL } = require('url');

// API Configuration
const BOCHA_API_ENDPOINT = 'https://api.bocha.cn/v1/web-search';

// Colors for terminal output (optional)
const colors = {
  reset: '\x1b[0m',
  bright: '\x1b[1m',
  dim: '\x1b[2m',
  red: '\x1b[31m',
  green: '\x1b[32m',
  yellow: '\x1b[33m',
  blue: '\x1b[34m',
  cyan: '\x1b[36m'
};

/**
 * Make HTTP request
 */
function makeRequest(url, options = {}) {
  return new Promise((resolve, reject) => {
    const parsedUrl = new URL(url);
    const client = parsedUrl.protocol === 'https:' ? https : http;
    
    const requestOptions = {
      hostname: parsedUrl.hostname,
      port: parsedUrl.port,
      path: parsedUrl.pathname + parsedUrl.search,
      method: options.method || 'GET',
      headers: {
        'Content-Type': 'application/json',
        'Accept': 'application/json',
        'User-Agent': 'OpenClaw-Bocha-Search/1.0',
        ...options.headers
      }
    };

    const req = client.request(requestOptions, (res) => {
      let data = '';
      res.on('data', chunk => data += chunk);
      res.on('end', () => {
        try {
          const response = JSON.parse(data);
          resolve({ status: res.statusCode, data: response });
        } catch (e) {
          resolve({ status: res.statusCode, data: data });
        }
      });
    });

    req.on('error', reject);
    
    if (options.body) {
      req.write(JSON.stringify(options.body));
    }
    
    req.end();
  });
}

/**
 * Search using Bocha API
 */
async function searchBocha(query, count = 10, freshness = 'noLimit', summary = true) {
  const apiKey = process.env.BOCHA_API_KEY;
  
  if (!apiKey) {
    throw new Error(
      'BOCHA_API_KEY environment variable is required.\n' +
      'Get your API key from: https://open.bocha.cn/\n' +
      'Then set it with: export BOCHA_API_KEY="your-key-here"'
    );
  }

  // Build request body according to Bocha API specification
  const requestBody = {
    query: query,
    count: Math.min(Math.max(count, 1), 50),
    freshness: freshness,
    summary: summary
  };

  try {
    const response = await makeRequest(BOCHA_API_ENDPOINT, {
      method: 'POST',
      headers: {
        'Authorization': `Bearer ${apiKey}`
      },
      body: requestBody
    });

    if (response.status >= 200 && response.status < 300) {
      // Check Bocha API response code
      if (response.data.code === 200) {
        return response.data.data;
      } else {
        throw new Error(`API error: ${response.data.msg || 'Unknown error'} (code: ${response.data.code})`);
      }
    } else if (response.status === 401) {
      throw new Error('Invalid API KEY. Please check your BOCHA_API_KEY.');
    } else if (response.status === 403) {
      throw new Error('Insufficient balance. Please recharge at https://open.bocha.cn/');
    } else if (response.status === 429) {
      throw new Error('Rate limit exceeded. Please wait before making more requests.');
    } else {
      throw new Error(`API request failed with status ${response.status}: ${JSON.stringify(response.data)}`);
    }
  } catch (error) {
    if (error.message.includes('BOCHA_API_KEY') || 
        error.message.includes('Invalid API KEY') ||
        error.message.includes('Insufficient balance') ||
        error.message.includes('Rate limit')) {
      throw error;
    }
    throw new Error(`Search failed: ${error.message}`);
  }
}

/**
 * Format results as markdown
 */
function formatResults(data, query) {
  if (!data || !data.webPages || !data.webPages.value || data.webPages.value.length === 0) {
    return `## 🔍 博查搜索结果: "${query}"\n\n未找到相关结果。`;
  }

  let output = `## 🔍 博查搜索结果: "${query}"\n\n`;
  
  if (data.webPages.totalEstimatedMatches) {
    output += `找到约 ${data.webPages.totalEstimatedMatches.toLocaleString()} 条结果（显示前 ${data.webPages.value.length} 条）\n\n`;
  }

  data.webPages.value.forEach((result, index) => {
    const title = result.name || '无标题';
    const url = result.url || result.hostPageUrl || '#';
    const snippet = result.summary || result.snippet || '无描述';
    const source = result.siteName || new URL(url).hostname;
    const date = result.datePublished || result.dateLastCrawled || '';
    
    output += `### ${index + 1}. [${title}](${url})\n`;
    output += `**来源**: ${source}`;
    if (date) {
      // Format date if available
      try {
        const dateObj = new Date(date);
        if (!isNaN(dateObj.getTime())) {
          output += ` | **时间**: ${dateObj.toLocaleDateString('zh-CN')}`;
        }
      } catch (e) {
        output += ` | **时间**: ${date}`;
      }
    }
    output += `\n\n`;
    output += `${snippet}\n\n`;
    output += `---\n\n`;
  });

  // Add images section if available
  if (data.images && data.images.value && data.images.value.length > 0) {
    output += `### 🖼️ 相关图片\n\n`;
    data.images.value.slice(0, 6).forEach((img, index) => {
      if (img.thumbnailUrl || img.contentUrl) {
        output += `[![图片${index + 1}](${img.thumbnailUrl || img.contentUrl})](${img.hostPageUrl || img.contentUrl}) `;
      }
    });
    output += `\n\n`;
  }

  return output;
}

/**
 * Main function
 */
async function main() {
  try {
    // Get input from command line arguments or stdin
    let input = '';
    
    if (process.argv.length > 2) {
      // From command line
      input = process.argv[2];
    } else {
      // From stdin
      const chunks = [];
      for await (const chunk of process.stdin) {
        chunks.push(chunk);
      }
      input = Buffer.concat(chunks).toString('utf-8');
    }

    if (!input.trim()) {
      console.error('Usage: bocha_search \'{\"query\": \"search term\", \"count\": 10}\'');
      process.exit(1);
    }

    // Parse input
    let params;
    try {
      params = JSON.parse(input);
    } catch (e) {
      // If not valid JSON, treat as plain query string
      params = { query: input.trim() };
    }

    const { query, count = 10, freshness = 'noLimit', summary = true } = params;

    if (!query) {
      throw new Error('Query parameter is required');
    }

    // Perform search
    const results = await searchBocha(query, count, freshness, summary);
    
    // Output formatted results
    const formatted = formatResults(results, query);
    console.log(formatted);
    
    // Also output raw JSON for programmatic use
    console.log('\n<!-- RAW_JSON_START -->');
    console.log(JSON.stringify(results, null, 2));
    console.log('<!-- RAW_JSON_END -->');

  } catch (error) {
    console.error(`${colors.red}Error: ${error.message}${colors.reset}`);
    
    if (error.message.includes('BOCHA_API_KEY')) {
      console.error(`\n${colors.yellow}Setup Instructions:${colors.reset}`);
      console.error('1. Visit https://open.bocha.cn/ to get an API key');
      console.error('2. Set the environment variable:');
      console.error('   export BOCHA_API_KEY="your-api-key-here"');
      console.error('3. Or add to ~/.openclaw/openclaw.json:');
      console.error('   {"skills": {"entries": {"bocha-search": {"env": {"BOCHA_API_KEY": "your-key"}}}}}');
    } else if (error.message.includes('Insufficient balance')) {
      console.error(`\n${colors.yellow}Please recharge your account at https://open.bocha.cn/${colors.reset}`);
    }
    
    process.exit(1);
  }
}

// Run main function
main();
```

### scripts/package.json

```json
{
  "name": "bocha-search-tool",
  "version": "1.0.0",
  "description": "Bocha AI Search API tool for OpenClaw",
  "main": "bocha_search.js",
  "scripts": {
    "search": "node bocha_search.js"
  },
  "keywords": ["search", "bocha", "chinese", "api"],
  "author": "OpenClaw Community",
  "license": "MIT",
  "dependencies": {}
}
```

### scripts/tool.json

```json
{
  "name": "bocha_web_search",
  "description": "Search the web using Bocha AI Search API. Optimized for Chinese content and queries. Requires BOCHA_API_KEY environment variable.",
  "parameters": {
    "type": "object",
    "properties": {
      "query": {
        "type": "string",
        "description": "The search query string (supports Chinese and English)"
      },
      "count": {
        "type": "number",
        "description": "Number of results to return (default: 10, max: 50)",
        "minimum": 1,
        "maximum": 50,
        "default": 10
      },
      "freshness": {
        "type": "string",
        "description": "Time filter for results",
        "enum": ["oneDay", "oneWeek", "oneMonth", "oneYear", "noLimit"],
        "default": "noLimit"
      }
    },
    "required": ["query"]
  },
  "command": "node ${baseDir}/scripts/bocha_search.js",
  "env": {
    "BOCHA_API_KEY": "${BOCHA_API_KEY}"
  }
}
```

